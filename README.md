# signde repository

Repository of skins for avdvplus/p3i based CoreELEC builds formerly maintained by jamal2362. 

See the [Kodi forum thread](https://forum.kodi.tv/showthread.php?tid=388348) for more information and discussion.

## Installation

1. Enable "Unknown Sources" in Kodi Settings > System > Add-ons
2. Enable "Update official add-ons from: Any repositories" in Kodi Settings > System > Add-ons
3. Install repository using zip or file manager source
    - Kodi File Manager Source: https://signde.github.io/repository.signde/
        - File Manager > Add Source > Edit/Add
            - Protocol: Web server directory (HTTPS)
            - Server address: signde.github.io
            - Remote path: repository.signde
    - ZIP Install: https://signde.github.io/repository.signde/repository.signde-1.3.zip
4. Install the skin from repo: signde repository > Look and Feel > Skins

## Moving to the new Arctic Fuse 3 ID

The signde editions for Omega and Piers now use `skin.arctic.fuse.3.signde`. Kodi treats this as a separate skin, so existing installations need a one-time manual install. The original Arctic Fuse 3 can stay installed alongside it.

1. Keep your old Arctic Fuse 3 data and switch to **Estuary**. If you uninstalled the old skin and deleted its data, restore a backup first.
2. In **Install from repository → signde repository → Look and feel → Skin**, install **Arctic Fuse 3 (avdvplus/p3i)** on Omega or **Arctic Fuse 3 (signde)** on Piers. Choose **No** when Kodi asks to switch skins.
3. Leave Kodi running in Estuary. Connect to your CoreELEC device over SSH and run the command below.

   ```sh
   kodi-send -a 'RunScript(special://home/addons/skin.arctic.fuse.3.signde/migrate.py)'
   ```

4. Confirm the copy on your TV. When Kodi reports that the copy is complete, go to **Settings → Interface → Skin** and select the skin you installed in step 2. Wait for the menus to rebuild and check your widgets.

Both skins include the script. It copies the current Kodi profile's skin settings, menus, widgets, AF3 users and view preferences. It leaves the old files untouched and backs up any signde files it replaces. Run it once in each Kodi profile you want to migrate.

## Changes

- December 28th 2026
    - Arctic Fuse 3 v79.3.8.8-omega
        - Updated to upstream v3.8.8. Select a row in the OSD information list to open its details. Press Left or Right to switch sections and Back to return to the list.
        - The Player Process Info shortcut still opens signde PPI. The dedicated OSD button opens the PPI/VS10 menu.
        - The new panels use CoreELEC’s live bitrates when Kodi leaves them blank and show Passthrough in place of repeated RAW channel labels.
    - Arctic Zephyr Reloaded v69.3.0.3
        - Fixed the question marks shown for combined ratings such as `US:R / US:Rated R`. Ratings such as `RatedG`, `RatedPG` and `RatedNR` still show the correct icons.
    - Skin Variables v2.3.25
        - Added support for AF3’s new video controls, including zoom and view mode.
    - TMDb Helper v6.22.9 and jurialmunkey common v0.2.41
        - Upstream tag `v6.22.9c` keeps the TMDb Helper version at 6.22.9 and requires the updated common module, which removes authentication details from request logs.
- December 21st 2026
    - Arctic Fuse 3 v78.3.8.6-omega and v75.3.8.6-piers
        - Updated to upstream v3.8.6, including new Tall and Cover views, more widget layouts and redesigned playback controls.
        - Fixed the DVD icon on untagged ISO files. AF3 now shows UHD Blu-ray for 4K, Blu-ray for 1080p and DVD for 480p or 576p. Other resolutions leave the source icon blank.
    - Arctic Fuse 2 v112.2.12.12, Bingie v41.2.0.2 and Aeon Nox SiLVO v71.10.0.4
        - Fixed incorrect disc icons for untagged ISO files. All three skins show DVD for 480p or 576p and Blu-ray for 1080p. For 4K, AF2 shows UHD Blu-ray. Bingie and SiLVO show Blu-ray alongside the separate 4K flag.
        - Explicit source tags still take priority. When the resolution is missing or inconclusive, the skins skip the disc icon.
    - Arctic Zephyr Martian v12.3.20.13
        - Updated to upstream Martian v3.20.13. Fixed the TV show and season headings when browsing episodes and corrected library header icons.
- December 17th 2026
    - Arctic Fuse 2 v111.2.12.12 and Arctic Fuse 3 v77.3.8.2-omega
        - **Choose version** and **Versions Manager** can show the highlighted version’s file name with its folder on a separate line. Long names and paths scroll.
        - Added an option to show the full file path when you highlight **Refresh** in movie information. This also works in AF3’s **Options** menu.
        - In AF2, go to **Skin Settings → Details → Versions**. In AF3, go to **Settings → Customisation → avdvplus/p3i → Versions**.
- December 16th 2026
    - Arctic Fuse 3 v76.3.8.2-omega and v74.3.8.2-piers
        - Updated to upstream v3.8.2.
        - Moved **Use signde media icons** and **Monochrome icons** to **Skin Settings → Details → Infoline**.
        - Changed the add-on ID to `skin.arctic.fuse.3.signde` so the fork can receive updates independently of jurialmunkey’s original skin.
        - Removed the old ID from both feeds. [Follow the migration steps](#moving-to-the-new-arctic-fuse-3-id) to keep your setup.
    - Skin Variables v2.3.23
        - Added support for AF3’s new home menu layout.
    - Arctic Splash v1.2.0
        - Reduced graphics memory use on the startup screen.
    - TMDb Helper v6.22.9
        - Retries missing provider ratings and cycles through extra fanart without repeats.
    - jurialmunkey common v0.2.40
        - Updated to the version required by TMDb Helper.

- December 12th 2026
    - Arctic Zephyr Reloaded v68.3.0.3
        - Fixed incorrect US movie rating icons for ratings such as `RatedG`, `RatedPG` and `RatedNR`.
    - Arctic Fuse 3 v75.3.7.5-omega
        - Updated to upstream v3.7.5.
        - Replaced the separate Boxes and two-row settings with AF3’s built-in Infoline editor under **Skin Settings → Details**.
    - Arctic Fuse 3 v73.3.7.5-piers
        - Updated to upstream v3.7.5.
    - Arctic Fuse 3 (Omega and Piers)
        - Moved the media icon settings to **Skin Settings → Details → Information**. Existing preferences carry over.
        - **Use signde media icons** shows codec icons in the library footer instead of above the plot. With the Flag style selected, the playback Infoline and its preview now use the same icon pack.
        - Fixed missing codecs in the Infoline preview and during playback when footer icons are enabled.
    - Skin Variables v2.3.21
        - Updated support for AF3’s settings menus.
    - Colored Studio Icons v1.0.0030
        - Added logos for Angel, Dark Age Cinema, Gaga Corporation and S4C.

- December 7th 2026
    - Arctic Fuse 3 v75.3.7.0-omega
        - Updated to upstream v3.7.0.
        - Restored optional scrolling for long plots. To turn it on, enable both **Use scrolling plot textboxes** and **Scroll textboxes** under **Skin Settings → Interface → Text**.
    - Arctic Fuse 3 v73.3.7.0-piers
        - Updated to upstream v3.7.0.
    - Skin Variables v2.3.16
        - Added support for focusing the current audio or subtitle track in AF3’s playback menu.

- December 5th 2026
    - signde Media Flags v1.0.2
        - Updated the AAC icons.
    - Arctic Fuse 2 v110.2.12.12
        - Added a monochrome option for media flags.
    - Arctic Fuse 3 v74.3.6.2-omega
        - Updated to upstream v3.6.2
        - Added a monochrome option for media flags.
    - Arctic Fuse 3 v73.3.6.2-piers
        - Updated to upstream v3.6.2
        - Added a monochrome option for media flags.
    - Skin Variables v2.3.15
        - Updated the preview used by the AF3 info line editor
    - Inter Unicode v0.0.2
        - Added the fonts used by Arctic Fuse 3

- November 27th 2026
    - signde Media Flags v1.0.1
        - Added monochrome versions of the media flags and an Auro-3D library icon.
        - Updated the colored resolution, audio and source icons.
    - signde PPI v18.2.7.5
        - Show the active Dolby Vision module and target maximum luminance when the build reports them.
        - Show detected picture borders and L5 detection status.
        - Recognize DTS:X on DTS-HD HRA and Auro-3D on DTS-HD MA in playback badges and PPI.
        - Fixed the CMv2.9 to CMv4.0 indicator when CMv4.0 metadata is appended.
    - Aeon Nox: SiLVO v70.10.0.4
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Arctic Fuse 2 v109.2.12.12
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Arctic Fuse 3 v74.3.5.11-omega
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Arctic Horizon 2 v65.0.8.30
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Arctic Zephyr 2 Resurrection v70.1.0.58
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Arctic Zephyr Martian v12.3.20.12
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D.
    - Arctic Zephyr Reloaded v67.3.0.3
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Bingie v40.2.0.2
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Confluence v67.5.1.3
        - Show startup border detection progress on p3i T5 and recognize DTS:X HRA and Auro-3D, with updated DTS 96/24 flags.
    - Arctic Fuse 3 v73.3.5.11-omega
        - Updated to upstream v3.5.11
    - Arctic Fuse 3 v73.3.5.11-piers
        - Updated to upstream v3.5.11
    - Arctic Zephyr Martian v11.3.20.12
        - Updated to upstream Martian v3.20.12
    - TMDb Helper v6.22.6
        - Updated to upstream v6.22.6
    - Skin Variables v2.3.12
        - Updated to upstream v2.3.12
    - Arctic Splash v1.1.4
        - Updated the weather artwork used by Arctic Fuse 3

- November 16th 2026
    - Arctic Fuse 3 v73.3.5.2-omega
        - Updated to upstream v3.5.2
    - Arctic Fuse 3 v73.3.5.2-piers
        - Updated to upstream v3.5.2
    - Arctic Zephyr Martian v11.3.20.11
        - Updated to upstream Martian v3.20.11
    - Arctic Zephyr 2 Resurrection v69.1.0.58
        - Updated to upstream Omega v1.0.58
    - TMDb Helper v6.22.1
        - Updated to upstream v6.22.1
        - Updated the Trakt, MDBList, and Kodi providers
    - Skin Variables v2.3.2
        - Updated to upstream v2.3.2
    - jurialmunkey Common Module v0.2.39
        - Updated to upstream v0.2.39
    - Arctic Backgrounds - Surrealist v1.0.2
        - Added artwork used by Arctic Fuse 3
    - Colored Studio Icons v1.0.0029
        - Updated to upstream v1.0.0029

- November 10th 2026
    - Arctic Zephyr 2 Resurrection v69.1.0.54
        - Fixed missing PPI and VS10 button icons during playback

- November 7th 2026
    - Arctic Fuse 3 v73.3.4.18-omega
        - Updated to upstream v3.4.18
    - Arctic Fuse 3 v73.3.4.18-piers
        - Updated to upstream v3.4.18
    - Arctic Zephyr Martian v11.3.20.7
        - Updated to upstream Martian v3.20.7
    - TMDb Helper v6.21.0
        - Updated to upstream v6.21.0
        - Updated the Trakt, MDBList, TVDb, Gemini, and Kodi providers
    - Skin Variables v2.2.14
        - Updated to upstream v2.2.14

- November 2nd 2026
    - Arctic Fuse 3 v73.3.4.15-omega
        - Fixed missing boxes around infoline details

- November 1st 2026
    - Arctic Fuse 3 v72.3.4.15-omega
        - Updated to upstream v3.4.15
    - Arctic Fuse 3 v73.3.4.15-piers
        - Updated to upstream v3.4.15
        - Improved Dolby Vision MEL/FEL icons in library views
    - Arctic Zephyr Martian v11.3.20.5
        - Updated to upstream Martian v3.20.5
    - TMDb Helper v6.20.2
        - Updated to upstream v6.20.2
        - Added optional Trakt, MDBList, TVDb, Gemini, and Kodi sync providers

- October 24th 2026
    - Arctic Fuse 3 v72.3.4.9-omega
        - Updated to upstream v3.4.9
    - Arctic Fuse 3 v73.3.4.9-piers
        - Updated to upstream v3.4.9
    - Arctic Splash v1.1.0
        - Updated to upstream v1.1.0

- October 23rd 2026
    - Arctic Fuse 3 v72.3.4.8-omega
        - Updated to upstream v3.4.8
    - Arctic Fuse 3 v73.3.4.8-piers
        - Updated to upstream v3.4.8

- October 22nd 2026
    - Arctic Fuse 3 v72.3.4.6-omega
        - Updated to upstream v3.4.6
    - Arctic Fuse 3 v73.3.4.6-piers
        - Updated to upstream v3.4.6
    - TMDb Helper v6.18.1
        - Updated to upstream v6.18.1
    - Arctic Splash v1.0.7
        - Updated seasonal splash artwork
    - Arctic Weather v1.0.4
        - Added weather artwork for Arctic Fuse 3
    - InfoTagger v0.1.0
        - Updated to upstream v0.1.0

- October 20th 2026
    - Arctic Fuse 3 v72.3.4.1-omega
        - Updated to upstream v3.4.1
    - Arctic Fuse 3 v73.3.4.1-piers
        - Updated to upstream v3.4.1
        - Improved recovery after updating the active skin
    - Arctic Splash v1.0.0
        - Added seasonal splash artwork for Arctic Fuse 3

- October 16th 2026
    - Arctic Zephyr 2 Resurrection v68.1.0.54
        - Updated to upstream v1.0.54

- October 13th 2026
    - Arctic Fuse 3 v72.3.3.12-omega
        - Updated to upstream v3.3.12
    - Arctic Fuse 3 v73.3.3.12-piers
        - Updated to upstream v3.3.12
    - Skin Variables v2.2.9
        - Updated to upstream v2.2.9
    - TMDb Helper v6.17.9
        - Updated to upstream v6.17.9

- October 10th 2026
    - Arctic Fuse 3 v72.3.3.9-omega
        - Updated to upstream v3.3.9
    - Arctic Fuse 3 v73.3.3.9-piers
        - Updated to upstream v3.3.9
    - Arctic Zephyr Martian v11.3.20.3
        - Updated to upstream Martian v3.20.3

- October 8th 2026
    - Arctic Fuse 3 v72.3.3.8-omega
        - Updated to upstream v3.3.8
    - Arctic Fuse 3 v73.3.3.8-piers
        - Updated to upstream v3.3.8
    - TMDb Helper v6.17.6
        - Updated to upstream v6.17.6

- October 5th 2026
    - Arctic Fuse 3 v72.3.3.7-omega
        - Updated to upstream v3.3.7
    - Arctic Fuse 3 v73.3.3.7-piers
        - Updated to upstream v3.3.7
    - Skin Variables v2.2.8
        - Updated to upstream v2.2.8

- October 3rd 2026
    - Arctic Fuse 3 v73.3.3.5-piers
        - Added new v22 Piers fork with optional signde colored media icons
    - signde repository
        - Added Arctic Fuse 3 and its supporting addons to the Piers feed
    - Arctic Fuse 3 v72.3.3.5-omega
        - Updated to upstream v3.3.5
    - Skin Variables v2.2.6
        - Updated to upstream v2.2.6
    - TMDb Helper v6.17.5
        - Updated to upstream v6.17.5

- September 30th 2026
    - TMDb Helper v6.17.4
        - Updated to upstream v6.17.4
    - Arctic Fuse 2 v108.2.12.12
        - Moved colored media icons to the shared signde Media Flags addon
    - Arctic Fuse 3 v72.3.3.3
        - Moved colored media icons to the shared signde Media Flags addon
    - Arctic Zephyr Reloaded v66.3.0.3
        - Added signde media icons when colored icons are enabled
    - signde Media Flags v1.0.0
        - Added a shared collection of custom colored media icons for reuse in skins
    - Studio Icons - Coloured v1.0.0028
        - Updated to upstream v1.0.0028 with additional studio logos
    - signde repository v1.3
        - Added separate feeds for Kodi 21 (Omega) and Kodi 22 (Piers), preserving updates for existing installations.

- September 28th 2026
    - Arctic Fuse 3 v71.3.3.3
        - Updated to upstream v3.3.3
    - Arctic Zephyr Martian v11.3.20.2
        - Updated to upstream Martian v3.20.2
    - Arctic Zephyr 2 Resurrection v68.1.0.53
        - Updated to upstream Omega v1.0.53

- September 22nd 2026
    - Arctic Fuse 3 v71.3.3.2
        - Updated to upstream v3.3.2
    - Skin Variables v2.2.4
        - Updated to upstream v2.2.4

- September 18th 2026
    - Arctic Zephyr Martian v11.3.20.1
        - Updated to upstream Martian v3.20.1

- September 17th 2026
    - TMDb Helper v6.17.3
        - Updated to upstream v6.17.3

- September 16th 2026
    - signde PPI v17.2.7.5
        - Codec badges now appear for videos with no audio track or an unrecognized audio format.
    - Arctic Fuse 3 v71.3.3.0
        - Updated to upstream v3.3.0
    - Skin Variables v2.2.3
        - Updated to upstream v2.2.3

- September 14th 2026
    - Arctic Fuse 3 v71.3.2.19
        - Fixed missing codec information in the Video menu during playback.
    - signde PPI v16.2.7.5
        - Fixed the VS10 status display when changing output formats during playback.

- September 12th 2026
    - Arctic Zephyr Martian v11.3.20.0
        - Updated to upstream Martian v3.20.0
    - signde PPI v15.2.7.5
        - Added a Top/Bottom option for the Dolby Vision pill in codec badges, with Top as the default (requested by @Aemstel via kodi forum).
        - Updated PPI to indicate when audio output is being decoded (requested by @MrMojoRisin85 via avsforum).

- September 9th 2026
    - Arctic Fuse 3 v70.3.2.19
        - Changed the Video OSD PPI/VS10 selector to open on Select/click or Up instead of automatically on focus
    - Arctic Fuse 2 v107.2.12.12
        - Changed the Video OSD PPI/VS10 selector to open on Select/click or Up instead of automatically on focus

- September 6th 2026
    - Arctic Fuse 3 v69.3.2.19
        - Updated to upstream v3.2.19
    - InfoTagger v0.0.9
        - Added required dependency for TMDb Helper v6.17.1
    - Texture Maker v0.2.11
        - Updated to upstream v0.2.11
    - signde PPI v14.2.7.5
        - Fixed VS10 dialog navigation so Player Process Info remains selectable
    - Arctic Fuse 2 v106.2.12.12
        - Fixed the Video OSD Player Process Info button
    - TMDb Helper v6.17.1
        - Updated to upstream v6.17.1
    - signde PPI v13.2.7.5
        - Forked TinyPPI as signde PPI under the independent `script.signde.tinyppi` add-on ID so it can coexist with the original add-on
        - Added the shared Player Process Info layout and CoreELEC 21 `Player.Process` integration
        - Added Classic and Modern background modes, with Classic as the default
    - Arctic Fuse 3 v68.3.2.16
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Arctic Fuse 2 v105.2.12.12
        - Restored the Interface setting used to enable custom media icons
        - Added an entirely new set of optional custom media icons, including Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Aeon Nox Silvo v69.10.0.4
        - Assigned the independent `skin.aeon.nox.silvo.signde` add-on ID to prevent conflicts with upstream releases
        - Added Profile 7 MEL/FEL media flags
        - Fixed background video display
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Arctic Horizon 2 v64.0.8.30
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Arctic Zephyr Reloaded v65.3.0.3
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Arctic Zephyr Martian v11.3.19.13
        - Assigned the independent `skin.arctic.zephyr.martian.signde` add-on ID to prevent conflicts with upstream releases
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Arctic Zephyr 2 Resurrection v68.1.0.52
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Bingie v39.2.0.2
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
    - Confluence v66.5.1.3
        - Assigned the independent `skin.confluence.signde` add-on ID to prevent conflicts with upstream releases
        - Added Profile 7 MEL/FEL media flags
        - Delegated Player Process Info and playback codec badges to signde PPI
- August 31st 2026
    - TMDb Helper v6.16.7
        - Updated to upstream v6.16.7
- August 28th 2026
    - Studio Icons - Coloured v1.0.0027
        - Updated to upstream v1.0.0027
    - TMDb Helper v6.16.5
        - Updated to upstream v6.16.5
- August 21st 2026
    - Arctic Fuse 2 v101.2.12.12
        - Added optional audio channel-layout artwork, Dolby Vision enhancement-layer indicators, and unified modern Player Process Info styling
    - Arctic Fuse 3 v65.3.2.16
        - Added an option to hide audio channel-layout artwork and improved media flag compatibility with legacy and NFO codec values
    - Aeon Nox Silvo v65.10.0.4
        - Added an option to hide audio channel-layout artwork
    - Arctic Zephyr 2 Resurrection v66.1.0.52
        - Updated to upstream 1.0.52
    - TMDb Helper v6.16.4
        - Updated to upstream v6.16.4
    - Arctic Fuse 3 v64.3.2.16
        - Updated to upstream 3.2.16
    - Arctic Fuse 2 v100.2.12.12
        - Improved Atmos and DTS:X detection in library information and fixed stale codec information while browsing the library
    - Confluence v63.5.1.3
        - Improved Atmos and DTS:X detection in library and playback information
    - Arctic Horizon 2 v62.0.8.30
        - Improved Atmos and DTS:X media flag detection
    - Arctic Zephyr 2 Resurrection v66.1.0.51
        - Improved DTS:X media flag and label detection
    - Aeon Nox Silvo v64.10.0.4
        - Improved Atmos and DTS:X detection in library views and OSD information
- August 17th 2026
    - Aeon Nox Silvo v63.10.0.4
        - Added audio channel-layout artwork and Dolby Vision enhancement-layer indicators from Tiny PPI
- August 15th 2026
    - Arctic Horizon 2 v61.0.8.30
        - Added avdvplus/p3i support and improved Dolby Vision dual-track and L5 active-area information in Player Process Info
- August 14th 2026
    - Arctic Fuse 3 v64.3.2.15
        - Added audio channel-layout artwork and Dolby Vision enhancement-layer indicators from Tiny PPI
- August 7th 2026
    - Bingie v37.2.0.2
        - Added back missing VS10 and PPI assets
- August 2nd 2026
    - Arctic Fuse 3 v63.3.2.15
        - Updated to upstream 3.2.15
    - TMDb Helper v6.16.3
        - Updated to upstream v6.16.3
    - Arctic Fuse 3 v63.3.2.14
        - Updated media flag icons
    - Studio Icons - Coloured v1.0.0026
        - Updated to upstream v1.0.0026
- July 21st 2026
    - Arctic Fuse 3 v62.3.2.14
        - Updated to upstream 3.2.14, improved recovery after updating the active skin, and updated media flag icons
    - Arctic Fuse 2 v99.2.12.12
        - Fixed Dolby Vision L5 active-area offsets in Player Process Info
    - Aeon Nox Silvo v62.10.0.4
        - Fixed Dolby Vision L5 active-area offsets in Player Process Info
    - Arctic Zephyr 2 Resurrection v65.1.0.51
        - Fixed Dolby Vision L5 active-area offsets in Player Process Info
    - Arctic Zephyr Reloaded v63.3.0.3
        - Fixed Dolby Vision L5 active-area offsets in Player Process Info
    - Bingie v36.2.0.2
        - Fixed Dolby Vision L5 active-area offsets in Player Process Info
    - Confluence v62.5.1.3
        - Fixed Dolby Vision L5 active-area offsets in Player Process Info
    - TMDb Bingie Helper v2.1.0.3
        - Updated to upstream v1.0.3
    - Bingie Common v1.0.1
        - Updated to upstream v1.0.1
- July 18th 2026
    - Arctic Fuse 3 v61.3.2.13
        - Fixed L5 active offsets in PPI and hid footer media flags in wall views
- July 17th 2026
    - Arctic Fuse 3 v60.3.2.13
        - Added optional codec media flags in library footer, updated media flag icons, and improved media flag matching
    - TMDb Bingie Helper v1.0.4
        - Fixed Trakt in-progress widgets when episode counts are missing
- July 9th 2026
    - Arctic Fuse 3 v59.3.2.13
        - Updated to upstream 3.2.13
- July 7th 2026
    - Arctic Zephyr 2 Resurrection v64.1.0.51
        - Added source-quality media flags and improved Atmos media matching
- July 5th 2026
    - Bingie v35.2.0.2
        - Fixes for Trakt compatibility
    - Arctic Fuse 2 v98.2.12.12
        - Fixes for Trakt compatibility
    - Arctic Fuse 3 v58.3.2.11
        - Fixes for Trakt compatibility
    - Arctic Zephyr 2 Resurrection v63.1.0.51
        - Fixes for Trakt compatibility
    - Arctic Zephyr Reloaded v62.3.0.3
        - Fixes for Trakt compatibility
- July 3rd 2026
    - Arctic Zephyr 2 Resurrection v62.1.0.51
        - Fixed Atmos media badges in library views
    - Arctic Zephyr 2 Resurrection v61.1.0.51
        - Fixed small PPI display issues
    - Restored Arctic Zephyr 2 Resurrection v60.1.0.51
- June 27th 2026
    - Aeon Nox Silvo v61.10.0.4
        - Fixed small PPI display issues
    - Restored Aeon Nox Silvo v60.10.0.4
    - Bingie v34.2.0.2
        - Added missing heading icons on PPI
    - Bingie v34.2.0.2
        - Tweaked DTS-X and Atmos media icon matching - [11](https://github.com/signde/repository.signde/issues/11)
- June 24th 2026
    - Added Bingie support v33.2.0.2
    - Fixed small PPI display issues in Arctic Fuse 3 v57.3.2.11, Arctic Fuse 2 v97.2.12.12, Arctic Zephyr Reloaded v61.3.0.3, and Confluence v61.5.1.3
- June 21st 2026
    - Updated Arctic Fuse 3
    - Updated Skin Variables dependency
    - Restored Confluence
    - Restored Arctic Zephyr Reloaded
    - Restored Arctic Fuse 2
- June 20th 2026
    - Fixed repo branch paths
    - Restored Arctic Fuse 3
    - Initial repo creation
