import importlib.util
import tempfile
import unittest
import zipimport
from pathlib import Path
from unittest.mock import Mock, patch
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKIN = 'skin.arctic.fuse.3.signde'


def packaged_script(feed):
    # Pages checks out the published packages without the skin submodules.
    folder = ROOT / 'addons' / feed
    addon = ET.parse(folder / 'addons.xml').find(f"./addon[@id='{SKIN}']")
    archive = folder / addon.findtext('extension/path')
    return zipimport.zipimporter(str(archive / SKIN))


spec = packaged_script('omega').find_spec('migrate')
migration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(migration)
OLD, NEW = migration.OLD, migration.NEW
SV = Path('script.skinvariables')


class MigrationTests(unittest.TestCase):
    def test_both_editions_ship_the_same_script(self):
        self.assertEqual(packaged_script('omega').get_source('migrate'),
                         packaged_script('piers').get_source('migrate'))
        self.assertEqual(NEW, SKIN)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name).resolve() / 'addon_data'
        self.source = self.write(Path(OLD, 'settings.xml'), f'''<settings>
            <setting id="currentskin">{OLD}</setting>
            <setting id="Footer.EnableCodecs" type="bool">false</setting>
            <setting id="script-skinvariables-generatoruser-test-hash">old</setting>
            <setting id="script-skinviewtypes-checksum">old</setting>
            <setting id="script-skinvariables-kodiprofile">old</setting>
        </settings>''')
        self.target = Path(NEW, 'settings.xml')

    def write(self, path, content):
        file = self.data / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content)
        return file

    def test_profile_and_skin_users(self):
        self.write(SV / (OLD + '-viewtypes.json'), '{}')
        self.write(SV / 'logins' / OLD / 'skinusers.json', '[{"slug":"user-test"}]')
        self.write(SV / 'nodes' / OLD / 'home.json', f'["special://home/addons/{OLD}/icon.png"]')
        self.write(SV / 'nodes' / (OLD + '-user-test') / 'hubs.json',
                   f'["?skin={OLD}-user-test","{OLD}","?skin={NEW}"]')
        self.write(SV / 'nodes' / (OLD + '.backup') / 'home.json', '[]')
        self.write(SV / 'skinsettings' / OLD / 'generated.xml', 'ignored')
        before = {p: p.read_bytes() for p in self.data.rglob('*') if p.is_file()}
        files = migration.prepare(self.data)
        self.assertEqual(len(files), 5)
        self.assertIsNone(migration.install(self.data, files))
        for path, content in before.items():
            self.assertEqual(path.read_bytes(), content)
        settings = {s.get('id'): s.text for s in ET.parse(self.data / self.target).getroot()}
        self.assertEqual(settings, {'currentskin': NEW, 'Footer.EnableCodecs': 'false'})
        self.assertIn(SV / (NEW + '-viewtypes.json'), files)
        self.assertIn(SV / 'logins' / NEW / 'skinusers.json', files)
        self.assertIn(NEW.encode(), files[SV / 'nodes' / NEW / 'home.json'])
        self.assertEqual(files[SV / 'nodes' / (NEW + '-user-test') / 'hubs.json'].decode(),
                         f'["?skin={NEW}-user-test","{OLD}","?skin={NEW}"]')

    def test_repeat_preserves_previous_target(self):
        self.write(self.target, 'previous')
        backup = migration.install(self.data, migration.prepare(self.data))
        self.assertEqual((backup / self.target).read_text(), 'previous')
        self.assertEqual(migration.prepare(self.data)[self.target], (self.data / self.target).read_bytes())

    def test_invalid_input_or_redirected_destination(self):
        node = self.write(SV / 'nodes' / OLD / 'home.json', 'broken')
        with self.assertRaises(ValueError):
            migration.prepare(self.data)
        node.write_text('[]')
        (self.data / NEW).symlink_to(self.data / OLD, target_is_directory=True)
        with self.assertRaises(ValueError):
            migration.prepare(self.data)

    def test_partial_failure_rolls_back(self):
        original = self.write(self.target, 'previous')
        files = {self.target: b'new', Path(NEW, 'second'): b'two', Path(NEW, 'third'): b'three'}
        replace = Path.replace

        def fail_last(source, dest):
            if dest.name == 'third':
                raise OSError('simulated write failure')
            return replace(source, dest)

        with patch.object(Path, 'replace', fail_last), self.assertRaises(OSError):
            migration.install(self.data, files)
        self.assertEqual(original.read_text(), 'previous')
        self.assertFalse((self.data / NEW / 'second').exists())

    def test_active_skins_and_cancel_never_write(self):
        kodi, gui, vfs = Mock(), Mock(), Mock()
        vfs.translatePath.return_value = str(self.data)
        gui.Dialog.return_value.yesno.return_value = False
        with patch.dict('sys.modules', xbmc=kodi, xbmcgui=gui, xbmcvfs=vfs):
            for skin in (OLD, NEW, 'skin.estuary'):
                kodi.getSkinDir.return_value = skin
                migration.main()
        gui.Dialog.return_value.yesno.assert_called_once()
        self.assertFalse((self.data / NEW).exists())
