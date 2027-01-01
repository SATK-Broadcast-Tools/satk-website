## 1 Introduction

voyzSESSION PRO is recording and mixing software (DAW) for speech productions: voice-over and off-screen commentary to picture, dubbing, radio features, podcasts and audiobooks.

For productions to picture, you load a video, record the text in sync with it {{and export the finished mix as an audio file or directly in the video or in the MXF.}{and export the finished mix as an audio file or directly in the video.}} Pure audio productions such as a podcast, audiobook or radio feature work without video. For these there is the Script Editor, loudness profiles for radio, podcast and audiobook, {{and export formats such as MP2, MP3, FLAC and Opus.}{and export formats such as WAV, AAC and FLAC. If you like, you can hand over a project you started on the iPad to voyzSESSION PRO on the Mac ([Section 15.9](#k15-9)).}}

### 1.1 Assist mode and Manual mode

|                   | Assist mode                                                     | Manual mode                                         |
|-------------------|-----------------------------------------------------------------|-----------------------------------------------------|
| Intended for      | Voice artists, editors and video editors without audio training | Sound engineers and audio engineers                 |
| Who mixes         | The automatic mix (AUTO MIX)                                    | You, with the full feature set of a professional DAW                       |
| Typical use       | Recording and fast delivery                                     | Editing and fine mixing                             |
| Result            | Mix to the selected loudness standard at the push of a button   | Full control over {{faders, plugins and automation}{faders, sound modules and automation}}    |

Manual mode takes what the AUTO MIX calculated in Assist mode as its starting point. You can record in both modes.

### 1.2 System requirements

{{|                 | Recommended                                      | Minimum                                       |
|-----------------|--------------------------------------------------|-----------------------------------------------|
| Mac             | Apple silicon (M1 or later)                      | Intel Mac with AVX2 and FMA (runs, not recommended)         |
| Operating system| macOS 14 Sonoma or later                         | macOS 14 Sonoma                               |
| Memory          | 32 GB for projects over 30 minutes with 4K video | 16 GB                                         |
| Storage         | SSD                                              | 5 GB free, plus space for the project material|
| Audio           | Audio interface with microphone and headphones   | Built-in microphone or USB microphone         |

On Intel Macs and with less than 16 GB of memory, the app shows a one-time hardware notice at first launch. The audio driver for remote recording requires macOS 13, the virtual camera macOS 12.3. macOS 14 meets both. On Intel Macs the app needs a processor with AVX2 and FMA. All Intel Macs for which Apple offers macOS 14 have them; on other processors the app shows a notice and does not start. Transcription in the Script Editor takes considerably longer on Intel Macs than on Macs with Apple silicon.

}{|                 | Recommended                                      | Minimum                                       |
|-----------------|--------------------------------------------------|-----------------------------------------------|
| iPad            | iPad with an M-series chip                       | Any iPad that runs iPadOS 26                  |
| Operating system| iPadOS 26 or later                               | iPadOS 26                                     |
| Storage         | 5 GB free                                        | Space for the project material, plus about 720 MB for the speech model |
| Audio           | Audio interface with microphone and headphones   | Built-in microphone or USB microphone         |

You only need the speech model if you transcribe ([Section 5.2](#k5-2)). The app runs in full screen and in landscape. If your iPadOS allows a smaller window, the whole interface shrinks with it.

}}{{### 1.3 Installation

1.  Download the current version (`voyzsession-<version>.dmg`) from pegelwerk.com.
2.  Open the DMG and drag voyzSESSION PRO into the Applications folder. The virtual camera only works if the app is located there.
3.  Start the app. macOS asks for access to the microphone. Allow it, otherwise recording is not possible.
4.  The first time you open the prompter, macOS asks for speech recognition. Allow this as well, so that the text can follow your voice.

The app announces new versions with the UPDATE badge in the header bar.

}{### 1.3 Installation

1.  Download voyzSESSION PRO from the App Store.
2.  Open the app. iPadOS asks for access to the microphone. Allow it, otherwise recording is not possible.
3.  The first time you open the prompter, iPadOS asks for speech recognition. Allow this as well, so that the text can follow your voice.

New versions come through the App Store.

}}{{### 1.4 License and trial period

At first launch, the "voyzSESSION PRO - License" window opens. It shows two paths side by side: **Try free for 7 days** on the left, **Already have a license?** for signing in on the right. Below them is the tick box for the license agreement. You can reopen it at any time with **License...** in the app menu or with the license badge in the header bar.

First tick **I accept the license agreement**. Without it, neither the trial nor the sign-in starts; the app then highlights the line with the tick box. **Read the license agreement** shows the agreement in the app; later you find it under **License agreement...** in the app menu. Once you have agreed, the tick box disappears and the window names the version of the agreement you accepted.

**Trial:** **Start trial** unlocks all features for 7 days, without an email address and once per Mac. An address for news is optional and needs its own tick. A badge in the header bar shows the remaining days.

**Sign in** after your purchase, without a password:

1.  Enter the email address of your purchase and click **Send code**.
2.  Enter the 6-digit code from the email and click **Sign in**. You can also click the link in the email instead.

If you have a license key, on first launch click **Or paste the license key from your purchase e-mail ...** under **Already have a license?** (the link in the purchase email opens the field by itself), paste it under **License key** or drag the `license.lic` file onto the window, then click **Activate**.

The Mac checks the license online automatically and needs an internet connection at least once every 90 days. With a subscription, it also has to go online once after each renewal, so about once a month with a monthly subscription; without a connection, the app keeps working for three more days, after that only the export is locked. Recording, editing and mixing need no internet. **Check online** runs the check at once. **Sign out this Mac** frees the license for another Mac. The Mac needs an internet connection for this; if the license server cannot be reached, the Mac stays signed in. **Buy License** leads to the shop; with a subscription, the button is called **Manage subscription**.

**Mac without internet:** With a perpetual license or a yearly subscription, you can activate a Mac that is never online.

1.  In the license window, click **Activate without internet...** and then **Save request file...**.
2.  Transfer the file to a computer with internet, open [pegelwerk.com/offline](https://pegelwerk.com/offline), choose the file and confirm with the code you receive by email. Then save the license file.
3.  On the Mac without internet, open the license file with **Open license file...**, or drag it onto the license window.

With a perpetual license, the license file does not expire. With a yearly subscription, it is valid until the end of the paid period; after each renewal, get a new one the same way, the app reminds you. **Release this Mac...** frees the license for another Mac: without internet, the app saves a release file that you upload on the same web page. The monthly subscription and the trial need internet.

When the trial period has ended, the app still opens projects, plays back and records; saving and export are locked until you sign in or activate a license. The same applies when the Mac could not check the license online in time. When a subscription has expired, only export is locked and saving keeps working. The recovery copy keeps running in every case, so your work is not lost.

}{### 1.4 Subscription and free features

You can record and edit without a subscription, with no time limit. You need a subscription for mixing and for exporting the mix.

| Without a subscription | With a subscription |
|------------------------|---------------------|
| Recording, including multitrack and with an interface | **AUTO MIX** |
| Loading a video, prompter | **MIXER** with all sound modules, including noise reduction |
| Playback and monitoring | Export of the mix as an audio file or video |
| All editing functions, including the Script Editor with transcription | Export of stems and processed tracks |
| Edited tracks and single regions as files, without sound processing | |
| Handing over the project to the Mac | |

The **AUTO MIX**, **MIXER** and **EXPORT** buttons are always visible. Without a subscription, the **Subscription** page opens; after you subscribe, the app continues with what you tapped. On this page you choose a yearly or a monthly subscription. You pay with your Apple Account. If the App Store offers a free trial, it is shown on this page.

- **Exporting without a subscription:** Tap **EXPORT** and then **Export edited tracks without processing**. For each track you get a WAV file with your edits, fades and your clip gain correction.
- **Managing the subscription:** Settings \> **Subscription...** shows the status of your subscription and leads to its management. **Restore purchases** brings an existing subscription to a new iPad.
- **When the subscription ends,** all projects are kept. You can still open them, play them back and edit them, including projects with a finished mix.

}}## 2 The interface

The main window consists of three fixed areas: the header bar at the top, the work area in the middle and the transport bar with the playback and recording buttons at the bottom. The work area always shows the timeline; above it you show video, prompter and Script Editor as needed. The navigation bar can be shown between the work area and the transport bar.

{{}{### 2.9 Using your fingers

| Gesture | Effect |
|---------|--------|
| Tap | Select, press a button, set the playhead |
| Touch and hold (about half a second) | Opens the context menu, for example on regions, track headers, markers, sound modules and buttons such as **REC** and **PRE** |
| Double-tap | Enter or reset a value, delete a marker |
| Drag with one finger | Move a region, draw a time range, move a control |
| Drag with two fingers | Scroll the timeline |
| Pinch with two fingers | Zoom: horizontally the time, vertically the track height |

When you tap a locked button, it tells you the reason.

**Regions in the timeline:** Dragging moves a region, no matter where you take hold of it. When you tap a region, its handles appear ([Section 6.1](#k6-1)).

**With a keyboard, mouse or trackpad:** If you connect a keyboard, the keyboard shortcuts in this guide apply ([Appendix A](#anhang-a)). With a mouse or trackpad, a right-click does the same as touch and hold.

}}### 2.1 Header bar

The elements from left to right:

| Element                   | Function                                                                                                                                  |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
{{| FILE                      | New project, Open, Recent, Save, Save as, Templates ([Chapter 15](#k15))                                                                  |}{| Three lines               | Main menu with Edit, View, Settings and the information about the app ([Section 2.5](#k2-5)) |
| FILE                      | New project, Open, Recent, Save, Save as, Templates, handover to the Mac ([Chapter 15](#k15)) |}}
| PROJECT...                | Project settings: sample rate, frame rate, start timecode, profile, mix style                                                            |
{{| Project name with arrow   |}{| List icon with arrow      |}} Your **Sessions**: switch between several projects ([Section 15.4](#k15-4)) |
| VIDEO, PROMPTER, SCRIPT   | Show or hide video, prompter and Script Editor above the timeline ([Section 2.2](#k2-2))                                                   |
| MIXER                     | Lay the mixer over the main window ([Section 2.2](#k2-2))                                                                         |
| MEDIA                     | Show and hide the media bin                                                                                                               |
| OPEN VIDEO                | Open a video. When a video is loaded, an x for removing it appears next to it. Removing can be undone.                                   |
| LEVEL                     | Level Check for the microphone                                                                                                            |
| A/V...                    | Audio and video settings (interface, input and output)                                                                                    |

{{You open the user guide from the app menu: voyzSESSION PRO \> User Guide (Cmd+Shift+/). It is part of the app and works without an internet connection.

During the trial period, a badge labeled TRIAL shows the remaining days. When a new version is available, an UPDATE badge appears that leads to the download page.

}{You open this guide from the main menu with **User Guide**. It is part of the app and works without an internet connection.

}}### 2.2 Video, prompter and Script Editor

Above the timeline there are up to three areas. You show or hide each one separately: with **VIDEO**, **PROMPTER** and **SCRIPT** in the header bar or in the View menu (Cmd+1, Cmd+2, Cmd+3). A blue button shows that the area is visible. The timeline is always visible.

| Shown                                 | Layout                                                                  |
|---------------------------------------|-------------------------------------------------------------------------|
| Nothing                               | Only the timeline, at full height                                       |
| One area                              | Across the full width                                                   |
| Prompter or Script Editor and video   | Text on the left, video on the right                                    |
| Prompter and Script Editor            | One above the other, the prompter on top. With video, both are on the left |

- Drag the divider above the timeline up for more timeline and down for more room above it.
- Drag the divider between text and video to the right for more text and to the left for a larger video. The video never gets wider than the picture at this height; for a larger picture, give it more height.
- Double-click a divider to restore the automatic layout.
- The project saves which areas are shown and where the dividers are. A new project shows video and prompter.

**MIXER** lays the mixer over the main window. Clicking **MIXER** again or clicking **VIDEO**, **PROMPTER** or **SCRIPT** closes it.

### 2.3 Transport bar

{{- **Left:** Undo and Redo, a rocker switch for zooming the time axis and one for the track height.
- **Center:** }{The transport bar has two rows. The upper row is for recording and playback, the lower one for editing and export.

- **Top left:** }}\|\<\< (to the start), Rewind, **PLAY/STOP**, **REC**, **LOOP**, Fast forward, \>\>\| (to the end). A short press on a wind button jumps 1 second; holding it winds with increasing speed up to 32 times normal speed.
- {{**Position counter:**}{**Top center, position counter:**}} shows the current position, red while recording, green during playback. After a click you can enter a time. With a right-click you choose the display in timecode, minutes:seconds or samples.
- {{**Record group:**}{**Top right, record group:**}} **V-PUNCH** (punch by speech recognition), **PRE** (pre-roll before recording, 0 to 10 seconds) and **POST** (post-roll after the punch-out).
{{- **Right:** the}{- **Bottom left:** Undo and Redo, the grid ([Section 6.5](#k6-5)), **SHUFFLE** ([Section 6.3](#k6-3)) and the playback speed.
- **Bottom right:** the}} **ASSIST \| MANUAL** switch, the button for the mix style (it shows the active one, for example **REPORT** or **TRAILER**, [Section 7.1](#k7-1)), the **AUTO MIX** button (Assist mode only) and **EXPORT**.

{{Below the buttons is a hint line}{In the lower row, between the buttons, is a hint line}} in which the app reports the current operation, for example "Mix rendering...". Success messages appear in green. If **AUTO MIX** lights up blue, the saved mix no longer matches the project and should be recalculated.

**Playback speed:** The button to the right of **SHUFFLE** shows the playback speed, **1x** by default. A click opens the steps from **0.5x** to **3x**; the same steps are under View \> **Playback speed**. The pitch stays the same. This lets you listen through long interviews faster or check a passage more slowly. The speed only affects playback: export, bounce and recording always run at normal speed. While recording, with an armed track, while monitoring an input and {{when the computer cannot keep up}{when the iPad cannot keep up}} (then until you stop, with a notice), playback runs at 1x; the button then turns gray. Noise reduction keeps running at the chosen speed. Counter, playhead and picture show the position you are hearing. The speed is saved with the project.

### 2.4 Navigation bar

You show and hide the navigation bar with View \> Navigation bar. It shows the entire project as a waveform. A click jumps to the chosen position. A frame marks the visible section of the timeline, which you can move {{with the mouse}{with your finger}}.

On the left you enter the **START**, **END** and **LENGTH** of the range. On the right are the marker buttons: **MK +** sets a marker, the **MK** buttons with an arrow jump to the previous or next marker, and **MARKER** lists all markers and chapters to jump to and sets a chapter at the playhead ([Section 12.5](#k12-5)). A project can contain up to 999 markers.

{{### 2.5 Menu bar}{### 2.5 Main menu and File menu

The main menu (three lines at the top left) contains the Edit, View and Settings menus. You open the File menu with **FILE**. The shortcuts apply when a keyboard is connected.}}

| Menu            | Item                                                                                         | Shortcut            |
|-----------------|----------------------------------------------------------------------------------------------|---------------------|
{{| voyzSESSION PRO | About pegelWERK voyzSESSION PRO..., Stream Deck: install plugin..., Stream Deck: load layout | |
| voyzSESSION PRO | User Guide                                                                                   | Cmd+Shift+/         |
| voyzSESSION PRO | Show log in Finder                                                                           |                     |
| voyzSESSION PRO | Quit pegelWERK voyzSESSION PRO                                                               | Cmd+Q               |
}{| Main menu       | User Guide                                                                                   | Cmd+Shift+/         |
| Main menu       | About pegelWERK voyzSESSION PRO...                                                           |                     |
}}| File | New empty project | Cmd+N |
| File | New project with voice track, New from template ([Chapter 15](#k15)) |  |
| File | Open project... | Cmd+O |
| File | Recent |  |
| File | Save | Cmd+S |
| File | Save as... | Cmd+Shift+S |
| File | Revert to saved, Revert to backup ([Chapter 15](#k15)) |  |
| File | Save current as template... ([Chapter 15](#k15)) |  |
{{}{| File            | Hand over to the Mac... ([Section 15.9](#k15-9))                                             |                     |
}}{{| File            | Import AAF... ([Section 3.5](#k3-5))                                                         |                     |
}{}}| File | Import Hindenburg project... ([Section 3.5](#k3-5)) | |
| File            | Reconform... ([Section 6.13](#k6-13))                                                        |                     |
| File            | Export queue... ([Section 12.9](#k12-9))                                                     |                     |
| Edit            | Undo, Redo                                                                                   | Cmd+Z, Cmd+Shift+Z  |
| Edit            | Undo History                                                                                 |                     |
| Edit            | Cut, Copy, Paste                                                                             | Cmd+X, Cmd+C, Cmd+V |
| Edit            | Delete                                                                                       | Delete or Backspace |
| Edit            | Delete and move, Insert time                                                                 |                     |
| Edit            | Select All                                                                                   | Cmd+A               |
| Edit            | Spot..., Lock position, Set sync point at playhead                                           |                     |
| Edit            | Snap to grid (on/off)                                                                        |                     |
| Edit            | Bleep, Disguise voice, Bleep words... ([Section 6.14](#k6-14))                            |                     |
| View            | Video, Prompter, Script Editor (each on/off) ([Section 2.2](#k2-2))                          | Cmd+1, Cmd+2, Cmd+3 |
| View            | Navigation bar (on/off) ([Section 2.4](#k2-4))                                               |                     |
| View            | Loudness lane (on/off) ([Section 12.12](#k12-12))                                            |                     |
{{}{| View            | Chapters ([Section 12.5](#k12-5))                                                            | Cmd+Shift+K         |
}}| View            | Zoom in, Zoom out                                                                      | Cmd+=, Cmd+Minus        |
| View            | Zoom to selection, Zoom to fit the project                                             | Z, 0                |
| View | Playback speed: 0.5x to 3x ([section 2.3](#k2-3)) | |
| Settings        | General...                                                                                   | Cmd+,               |
| Settings        | Audio/Video...                                                                               |                     |
| Settings        | Key commands... ([Section 15.5](#k15-5))                                                     | Alt+K               |
| Settings        | Crossfade on overlap (on/off)                                                                |                     |
{{| Window          | Booth window                                                                                 | Cmd+Shift+B         |
| Window          | Chapters                                                                                     | Cmd+Shift+K         |
| Window          | Video window                                                                               | Cmd+9               |
| Window          | Video on: Automatic, an external display, As window, Show timecode ([Section 13.4](#k13-4)), Video hardware ([Section 13.5](#k13-5))  |                     |
}{| Settings        | Subscription... ([Section 1.4](#k1-4))                                                       |                     |
}}
[Section 6.4](#k6-4) describes the Edit menu.

New project, Open, Save, Revert to saved, Project backups and Templates {{are in the **FILE** button in the header bar and in the File menu.}{are in the **FILE** menu in the header bar.}}

## 3 Getting started

This chapter takes you from an empty project to your first recording.

### 3.1 Creating and saving a project

1.  Choose **FILE** \> **New empty project** (Cmd+N). For a plain voice recording there is **New project with voice track**, for a podcast **New from template** \> **Podcast (4 tracks, -16 LUFS)**. Cmd+O opens an existing project.
2.  Save the project right away with **FILE** \> **Save...** (Cmd+S){{, preferably on an SSD with enough space.}{. Give it a name. On the iPad, projects are always stored in the app's `Projects` folder; in the Files app you find it under **On My iPad** \> **voyzSESSION**.}}

The app writes recordings directly into the project folder. With a project that has not been saved yet, the first press of **REC** shows the message "Recording needs a project folder".

If you often work with the same track layout, create new projects with **FILE** \> **New from template** ([Chapter 15](#k15)).

### 3.2 Setting up the audio device

1.  Click **A/V...** in the header bar.
2.  {{Under **OUTPUT**, select your headphone output or your interface, and under **INPUT** your microphone.}{iPadOS determines the device: if you connect an interface or a USB microphone, the app uses it automatically. With an interface that has several inputs, you choose the input in the track header ([Section 4.1](#k4-1)).}}
3.  If you monitor yourself directly through the interface (direct monitor on the device), leave **Direct hardware monitoring (mute software monitor)** switched on. Without this option on your device, switch the setting off. {{You then hear yourself through the software.}{You then hear yourself through the app. For this you need headphones, preferably wired ones, because Bluetooth delays the sound. Through the iPad's speaker you would get feedback, so the app keeps the microphone silent there.}}

Always record with headphones. When playing back through speakers, the sound of the video gets into the microphone.

### 3.3 Setting the microphone level (Level Check)

You open the Level Check with **LEVEL** in the header bar. By default it does not appear on its own at startup.

1.  {{Select the microphone at the top.}{Check the input at the top.}}
2.  Speak a few sentences at the volume at which you will record later.
3.  Set the preamp gain on the interface so that the display reports "Optimal level".

| Display         | Peak level      | Action                                                |
|-----------------|-----------------|-------------------------------------------------------|
| No signal       | below -50 dBFS  | Check cable, microphone selection and phantom power   |
| Too quiet       | below -18 dBFS  | Increase the gain on the interface                    |
| Optimal level   | -18 to -3 dBFS  | Keep the setting                                      |
| Too loud        | above -3 dBFS   | Reduce the gain, otherwise the recording distorts     |

In the same window you select the loudness profile, that is, the standard you deliver to, for example EBU/ARD-ZDF or Podcast. The box "Don't show on next launch" is checked by default. If you want the Level Check to appear at every start, uncheck the box or switch it on under Settings \> General.

### 3.4 Loading a video

{{1.  Click **OPEN VIDEO** or drag the file into the window.
2.  MP4, MOV, M4V and MXF are supported. WebM is not supported.
3.  For MXF, the app first creates a playback copy (proxy). A progress bar shows the operation. The next time you open the file, the copy is reused.
}{1.  Tap **OPEN VIDEO** and choose the file, for example from iCloud Drive or a USB stick.
2.  MP4, MOV and M4V are supported. Only the Mac version opens MXF.
3.  The app copies the video into its own folder. With large files this takes a moment. The copy is in the app's `Videos` folder in the Files app; if you no longer need it, delete it there.
}}
If the video has more than two audio tracks{{, which is common with MXF, the}{, the}} "Which audio tracks do you want?" window appears:

- Check each track you need. By default, no track is selected.
- With the bracket next to a pair (1+2, 3+4 and so on) you create two mono tracks as one stereo track.
- **Choose the role for each row:** IT premix, Voice, Production sound, Music, Atmosphere, Stadium or Effects. The role later controls the AUTO MIX ([Chapter 7](#k7)).
- **Import** applies the selection. If you close the window instead, the entire import is canceled.

Videos with one or two audio tracks are imported without asking and without a role (**No role**).

**With a template:** If the project contains empty playback tracks from a template ([Section 15.4](#k15-4)), the sound of the video goes onto these tracks. The window is then preset, with checkboxes and roles as in the template. A note says how many tracks go onto the existing tracks of the template. You confirm with **Import**, so that you see a different track count in the new material before it takes effect. For videos with one or two audio tracks, the app assigns the tracks without asking. The window is only preset if track number and format (mono or stereo) match the template; otherwise new tracks are created as before.

{{You import a sequence from the video edit with an AAF file ([Section 3.5](#k3-5)).

}{}}{{### 3.5 Importing a sequence from the edit (AAF)

With File \> **Import AAF...** you bring the audio tracks of a sequence from the video edit into the open project, for example from Avid Media Composer, Adobe Premiere Pro or DaVinci Resolve. The tracks are added, and each clip lies at its timecode position.

1.  Choose File \> **Import AAF...** and open the AAF file.
2.  In the "Import AAF" window, decide whether **Import clip levels from the edit** applies. By default the switch is off: clip volume and level keyframes from the edit are ignored, and the AUTO MIX works with the raw material. When it is on, they act in addition to the leveling of the AUTO MIX, as a clip gain line on the take.
3.  Click **Import**. The app reads the sequence and decodes the media. A progress bar shows the operation.
4.  If media files are not at the path stated in the AAF, "Media files not found" appears. With **Choose folder...** the app searches for them in a folder and its subfolders; with **Import without them** the affected clips are missing.
5.  Check the roles (see below) and confirm.

The media can be embedded in the AAF or linked as separate files, including MXF OP-Atom from Avid. Clips, clip names, fades, track pan and pan automation are imported. Mono pairs that form a stereo track in the edit are combined into stereo tracks. In an empty project, the app takes over the start timecode of the sequence. If the project already contains material, the clips are placed according to the timecode of the project.

**Roles:** So that the AUTO MIX treats the tracks correctly, each track gets a role ([Section 7.1](#k7-1)).

- **From the track names:** If a mono track is called, for example, "Voice", "Voiceover", "Narrator", "Sprecher" or "Kommentar", it becomes a voice track. Names such as "Music", "Atmo" or "FX" result in the matching role.
- **From the content:** For tracks without a role in their name, the app listens to the sound and suggests a role in the "Roles from the content" window: production sound, music, effects or atmosphere. Speech is always suggested as production sound, because the voice track for the narration is usually only created afterwards, during recording. Check the suggestions and change them if necessary. **Without content roles** imports these tracks without a role.
- **Clips without speech on speech tracks:** If a production sound or voice track contains a clip without speech, such as a noise or room tone, the AUTO MIX would level it like speech. The app lists such clips. Checked clips go onto a separate track with a matching role. **Leave clips on their tracks** imports everything unchanged.

After the import, a report summarizes what was imported and what was not. Not imported are, among other things, clip and track effects, time warps (the clips play at original speed), pan on individual clips and special fade shapes, which are replaced by the standard shape. For clips with more than two channels, channels 1 and 2 are imported. The import is not possible during a recording or while saving.

}{### 3.5 Importing a Hindenburg project

}}{{**Importing a Hindenburg project:** }{}}File \> **Import Hindenburg project...** brings a project from Hindenburg (file `.nhsx`) into the open project{{ in the same way. You can also drag the file into the window.}{.}}

- Tracks, regions with position, length and name, fades, muted regions and tracks, pan, region groups, the existing transcript with speakers and the bin are imported.
- **Import region levels and track volume** is off by default{{, as with AAF.}{.}} When it is on, region levels, level curves and the track volume come along.
- In an empty project, chapters, markers and the episode details come along too. If the project already contains material, the chapters become markers.
- The tracks Speak, Interview, Ambience and Music get their role from the name.
- Effects and solo are not imported. The report after the import lists them.
- The audio files of the project must be available. Otherwise the app asks for the folder.

### 3.6 First recording

1.  In the track header of the voice track, click **R** to arm the track. The button lights up red.
2.  Press **REC**{{ or the R key}{}}. After the pre-roll (**PRE**, default 4 seconds) the recording starts.
{{3.  End recording and playback with the space bar. **STOP REC** or the R key ends only the recording, playback continues.
4.  Press the space bar to play back the recording.}{3.  End recording and playback with **PLAY/STOP**. **STOP REC** ends only the recording, playback continues.
4.  Press **PLAY/STOP** to play back the recording.

The recording continues when you switch to another app or lock the iPad. While the app is recording or playing, the screen does not turn off by itself. A phone call ends the recording; what was recorded up to then is kept.}}

[Chapter 4](#k4) describes recording in detail, [Chapter 7](#k7) automatic mixing and [Chapter 12](#k12) export.

## 4 Recording

Recording takes place on every track that is armed. Several tracks can be armed at the same time, and each of them is audible, as in other DAWs.

### 4.1 Track header

| Button  | Name                         | Function                                                                                                                                      |
|---------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| R       | Arm                          | REC records on this track.{{ Alt-click affects all tracks.}{}}                                                                                      |
| I       | Input monitoring (INPUT ONLY)| On: the input is always audible, also during playback and without R. Off (Auto Input): on an armed track, the input is only audible while stopped and during recording. Recording only happens with R. |
| M       | Mute                         | Mute the track                                                                                                                                |
| S       | Solo                         | Hear only this track                                                                                                                          |
| AC      | AutoCut                      | Automatically cuts the next recording at the pauses                                                                                           |
| MM      | Mic Mix | Automatic mixing of several microphones: the track that is speaking stays up, the others are lowered. Each click goes one step further (MM1 to MM3, then off) |
| IMPORT  | Import                       | Bring an audio file onto this track                                                                                                           |
| Input   | Input selection              | Input of the interface that feeds the track                                                                                                   |

{{The I button appears when hardware monitoring is switched off, and always on tracks whose input is voyzSESSION Return.}{The I button appears when hardware monitoring is switched off ([Section 15.2](#k15-2)).}} You can switch **R** and **I** during playback as well; the sound carries on without a gap.

The MM button appears on voice and production sound tracks. All tracks with MM form one group, voice and production sound together. It works from two tracks, in the monitoring and in the export alike. MM2 and MM3 give a track priority over tracks with MM1. On a stereo track both channels count.{{ The cue to the voice artist gets the tracks without this reduction.}{}} If MM cannot be switched on, the track's sidechain would depend on its own group ([section 8.6](#k8-6)); the app tells you so.

You create new tracks with **+ Tracks** above the track headers. In the **New Tracks** window, choose **Number** (1 to 16), **Format** (mono or stereo), **Role** and **Output** and click **Create**. Voice tracks are always mono. By default the output is set to **Group of the role**: voice tracks feed the VOICE group, tracks with any other role feed the IT group. If that group does not exist, the new track feeds the master. You can choose a different output here only in Manual mode ([Section 8.4](#k8-4)). Each new track gets the next free input of the interface. A project has at most 32 tracks.

Right-clicking the track header or clicking the gear icon gives you further commands:

- **Rename ...**, **Output** ([Section 8.4](#k8-4)), **Move up**, **Move down**
- **Voice match** (voice tracks only), combine into stereo or split, **View**
- **Role:** changes the role of the track, including that of a voice track. If a voice track gets a different role, it becomes a playback track. This does not work for the audio track of a video. Only a mono track can become a voice track.
- **Duplicate track**, **Make inactive** or **Make active**, **Hide track**, **Show all tracks**, **Track height** ([Section 6.9](#k6-9))
- **Render in place...** (Manual mode only, [Section 12.11](#k12-11))
- **Delete track**

You can also move tracks by dragging the track header. {{With Cmd-click or Shift-click you select several tracks.}{With a keyboard connected, you can select several tracks: hold Cmd or Shift and tap the track headers.}} The last voice track cannot be deleted. You change the color of a track in the mixer by double-clicking the track name.

### 4.2 Pre-roll, count-in and post-roll

- **PRE** (pre-roll) determines how long the video runs before the recording point. You can set 0 to 10 seconds; the default is 4 seconds. Double-click the number to enter a value.
- **POST** (post-roll) determines how long playback continues after the end of a range recording.
- During the pre-roll, the button counts down (for example "**PRE** 3.2s"), after that it shows **STOP REC**. Pressing it during the pre-roll cancels. While recording, it ends only the recording and playback continues, so you can punch in and out several times in one pass. {{The space bar stops both.}{**PLAY/STOP** stops both.}}
- **REC during playback** records immediately at the playhead, without a jump and without pre-roll (punch-in on the fly). The pre-roll only applies when starting from a stop.
- If you record over an existing take, the new recording replaces the overlapped part. Whatever lies before and after it is kept. A take that the new recording covers completely is not discarded. It goes into the take list ([Section 4.6](#k4-6)).

**Count-in and streamer:** Right-click **PRE** to choose how the entry is announced.

| Item                | Effect                                                                                                                                  |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Click every second  | One click in every second of the pre-roll (default)                                                                                     |
| Three beeps (ADR)   | 1 kHz beeps at 3, 2 and 1 second before the entry, the fourth beep stays silent. With a shorter pre-roll only the remaining beeps sound. |
| No count-in         | No sound in the pre-roll                                                                                                                |
| Streamer on picture | A white bar runs from left to right during the pre-roll and reaches the right edge exactly at the entry                                |

{{The count-in can also be heard in the cue, that is in the booth and at the remote end during remote recording. The streamer is shown by the booth window and by the video window above the picture. In the main window it runs in the timecode strip below the video.}{The streamer runs in the timecode strip below the video.}} The choice applies to all projects, like the length of the pre-roll.

### 4.3 Range, loop and punch

At the top of the ruler is a strip for a range. This range applies to both the loop and recording in the range.

- **Creating a range:** Drag in the empty strip. Dragging an edge changes the length, dragging in the middle moves the range, a double-click deletes it. Start, end and length can also be entered in the navigation bar.
- {{**LOOP** or the L key repeats}{**LOOP** repeats}} the range. If no range is set, the app uses the visible section.
- **Recording only in the range (punch):** A right-click on **REC** switches between "Record until STOP" and "Record in range". In the second case the range is shown in orange, and the recording starts and ends exactly at its edges. If you press REC during playback before the range, the recording waits for its start. Until then the button shows the waiting time (for example "**PUNCH** 2.5s"). Inside the range the recording starts immediately. If the playhead is behind the range or just before its end, playback stops, and the recording starts as from a stop, with pre-roll.

### 4.4 Voice Punch

With **V-PUNCH** you set the entry point after a slip of the tongue by speech:

1.  Press **V-PUNCH**.
2.  Speak the last error-free words before the slip.
3.  The app searches for this spot, sets the entry point in the pause after it, plays the pre-roll and starts recording. From there you speak again.

{{With Shift-click on **V-PUNCH** you additionally speak}{If you touch and hold **V-PUNCH**, you can choose **Replace only the mistake (say what follows)** in the menu. You then additionally speak}} the first words after the mistake. Then only the faulty part is replaced, and the original continues after it.

Requirements: the project is saved, the prompter is shown, the transport is stopped, a voice track is armed, {{macOS}{iPadOS}} speech recognition is allowed and the take has already been transcribed.

### 4.5 Markers

| Operation                    | Function                                     |
|------------------------------|----------------------------------------------|
{{| Alt+M or MK +                |}{| MK + (keyboard: Alt+M)       |}} Set a marker at the playhead        |
{{| 1 to 9                       |}{| Keyboard: 1 to 9             |}} Set a marker in slot 1 to 9                  |
{{| Shift+1 to 9                 |}{| Keyboard: Shift+1 to 9       |}} Jump to marker 1 to 9                        |
{{| Alt+comma, Alt+period        |}{| MK with arrow (keyboard: Alt+comma, Alt+period) |}} To the previous or next marker               |
| Drag the flag                | Move the marker                              |
| Click the label              | Name the marker                              |
| Double-click the flag        | Delete the marker (can be undone)            |

**Markers from a file:** If an imported WAV file contains markers, for example from a recorder, the app places them at the right position and shows how many there are. Undo first removes only the markers, the import stays.

**Timers for radio automation:** Right-clicking the flag opens a menu. Under **Timer for radio automation (cart)** you choose what happens at this point, for example "Intro ends, voice starts" or "Start the next item". The marker then carries the ID as its name, for example `INTe`. **No timer** takes it back. [Section 12.8](#k12-8) explains how the timers get into the file.

### 4.6 Takes per recording range (take list)

If you record the same passage several times, no pass is lost. A take that a new recording covers completely goes into the take list. Partly covered takes are cut as before. In the timeline only the take you chose last is heard.

Right-click the take to open the **Takes** submenu. The number of takes follows the name, for example "Takes (3)".

- At the top, with a check mark, is the take that is currently heard. Below it follow the other takes of this recording range.
- Clicking another take swaps it with the one that is heard. The chosen take goes to its recording position, the previous one goes into the list. A whole take is always swapped.
- **Rating** gives the take that is heard 1 to 5 points or **No rating**. The points appear in the list as stars after the name.
- **Delete other takes** removes the other takes of this recording range from the list. Their files then count as unused (media bin, group UNUSED).

Each of these actions can be undone. The take list is saved with the project. Insert time and Delete and move take the takes of the list along. Duplicate track copies only the take that is heard. As long as a track has a take list, it cannot be combined into a stereo track or split. To do so, first delete the other takes.

If a shorter take was swapped for a longer one, a gap can remain behind it, because the longer take had already cut the earlier recording there.

{{## 5 Prompter, Script Editor and booth window}{## 5 Prompter and Script Editor}}

The prompter shows the script during recording and follows the voice. The Script Editor shows what was spoken as text. There you can edit audio by selecting and deleting words.

### 5.1 Prompter

With **LOAD SCRIPT** you open a text file in .txt, .rtf or .pdf format (PDF only with a text layer). {{You can also drag the file into the window or paste the text with Cmd+V.}{Or you tap **EDIT** and paste the text.}}

While you speak, {{macOS speech recognition listens}{iPadOS speech recognition listens}} and keeps the current line in step. {{If you scroll with the mouse wheel, following pauses}{If you scroll the text with two fingers, following pauses}} for 8 seconds. If the prompter cannot follow the voice, for example because dictation is missing, it shows a notice. If dictation is {{switched off in macOS, macOS sends}{switched off in iPadOS, iPadOS sends}} the microphone audio to Apple's servers for recognition, and the prompter follows with a delay. If it is switched on, {{the Mac recognizes}{the iPad recognizes}} the speech itself.

| Operation                             | Function                                                                                                |
|---------------------------------------|---------------------------------------------------------------------------------------------------------|
| LANG                                  | Language of speech recognition, independent of the language of the app                                  |
| EDIT / DONE                           | Edit the text directly. Speech recognition pauses meanwhile.                                            |
| A- / A+, Cmd+Minus / Cmd+Plus / Cmd+0 | Font size                                                                                               |
| Arrow keys                            | One word forward or back                                                                                |
| Page Up, Page Down                    | 20 words forward or back                                                                                |
| Home                                  | To the start of the text                                                                                |
| Click a word                          | The word becomes the current line. If the text is linked to a recording, the timeline jumps as well.   |
| FROM TAKE                             | Creates a prompter text from the transcript of a recording                                              |

### 5.2 Script Editor

The Script Editor shows the transcript of all voice and production sound tracks, each track in its color. {{Transcription runs on the Mac itself.}{Transcription runs on the iPad itself, and your recordings are not sent anywhere.}} It starts as soon as the Script Editor is shown and then also covers every new recording. While it is hidden, the app only transcribes when a function needs the text (Voice Punch, **FROM TAKE** in the prompter) or when "Transcribe recordings automatically" is switched on under Settings \> General. If an imported project already contains a transcript ([Section 3.5](#k3-5)), the Script Editor opens by itself.

{{}{**Loading the speech model:** To transcribe, the app needs a speech model. The first time, it asks "Load speech model?". **Load** downloads about 720 MB from the internet, once only and preferably over Wi-Fi. You can keep working meanwhile, and the download also continues when you switch to another app. After that, transcription works without internet.

}}**Imported interviews:** An imported audio file initially has "No role", unless its name contains a marker such as "OT" or "DX". Without a role it gets no text. Choose **Production sound** with the role button in the track header, and the track is transcribed ([Section 7.1](#k7-1)). Tracks with other roles, such as music, effects or atmosphere, get no text.

- **Transcribe** appears as long as there is no text yet. If text is missing only for individual takes, the button is called **Transcribe missing**.
- A click on a word puts the playhead in the pause before it.
- **Editing audio:** {{Select words by dragging and press Delete.}{Select words by dragging, touch and hold the selection and choose **Delete**.}} The app cuts out the audio, places the cuts in the nearest pauses and closes the gap. The operation can be undone in one step. Only the speech tracks (Voice, Production sound) are cut, also with **Remove filler words**. Music, atmosphere and effects play on without a cut; their automation with the AUTO MIX ducks, the group and AUX curves, markers and chapters move with the speech. In a project with video the gap remains, so the sound stays with the picture.
- **Moving sentences:** {{Select words and press Cmd+X (Cmd+C only copies). Then click the word they should come before and press Cmd+V.}{Select words, touch and hold them and choose **Cut** (**Copy** leaves them in place). Then touch and hold the word they should come before and choose **Paste**.}} Text and sound move together, the speech tracks make room at that point, and music and atmosphere play on without a cut. The ducking of the music, the automation and any markers and chapters at that point move along with the sentence. In a project with video, pasting in the text is not available; paste in the timeline instead.
- **Correcting a word:** Double-click the word, change the text, press Return. This changes only the text, not the audio.
- **Detecting speakers:** If several people can be heard on one track, click **Speakers** and choose **Detect speakers**, then the number, from 2 to 6, or **Number unknown**. If several tracks have text, choose the track first. Detection runs {{on the Mac itself}{on the iPad itself}}. After that, the text shows who is speaking, for example "Speaker 1". If two voices sound alike, choose the exact number.
- **Changing a name:** Click the name, type the new name, press Return. The name changes throughout the project. Two speakers with the same name count as one person.
- **Assigning a speaker:** Select words, {{right-click and choose}{touch and hold them and choose}} **Assign speaker**, then a name or **New speaker**. This lets you correct passages where the detection was wrong.
- **Put each speaker on its own track** (**Speakers** button) divides the track by person. The new tracks are named after the speakers and inherit the settings of the original track. Positions in the timeline do not change. **Remove speaker names** removes the names from this track.
- When the Script Editor is narrow, the **Speakers** button is hidden. You then reach the menu by right-clicking in the text.
- **Remove filler words** searches for filler words such as "uh", **Text search** finds passages in the transcript.
- **TEXT EXPORT** saves the transcript or subtitles (SRT, VTT, TXT, JSON).
- **Bleep** and **Disguise voice:** mark wo{{rds and choose the command with a right-click}{rds, touch and hold them and choose the command}} ([Section 6.14](#k6-14)).

The word timings are suitable for orientation. For very precise edits, you should listen to the result.

{{### 5.3 Booth window

The booth window (Window \> Booth window, Cmd+Shift+B) is intended for a monitor in the voice booth connected via HDMI. It shows the prompter on the left and the picture with timecode on the right. During recording a red frame appears; during the pre-roll the timecode turns red. The prompter in the booth window runs in sync with the prompter in the main window. If a second display is connected, the window opens there in full screen.

}{}}## 6 Editing in the timeline

The timeline shows all tracks and is always visible in the main window. It gets more room when you hide the areas above it or drag the divider up ([Section 2.2](#k2-2)). Here you cut, move and fade the takes.

### 6.1 Editing takes

{{The upper and lower halves of a take respond differently:

| Area                      | Dragging                                                    |
|---------------------------|-------------------------------------------------------------|
| Lower half                | Moves the take                                              |
| Upper half                | Marks a yellow selection in the take                        |
| Left or right edge        | Shortens or lengthens the take (trims)                      |
| Fade handle at the corner | Sets a fade-in or fade-out                                  |
| Empty area of a track     | Draws a time range across tracks ([Section 6.3](#k6-3))     |

- Cmd-click adds takes to the selection, Cmd+A selects all takes.
}{**Dragging** moves a take, no matter where you take hold of it, also to another track. **Tapping** selects it and shows its handles:

| Handle on the tapped take | Effect |
|---------------------------|--------|
| Drag the bar at the left or right edge | Shorten or lengthen the take (trim) |
| Drag the round dot next to the edge | Set a fade-in or fade-out |
| Tap the button with the dB value | Set the clip gain ([Section 6.8](#k6-8)) |
| Tap **M** | Mute the take |
| Tap **X** | Delete the take |
| Drag in the upper half | Mark a yellow selection in the take |

If a take is very flat or narrow, not all buttons fit into it. Zoom in with two fingers, or touch and hold the take: the menu contains all commands. Dragging on the empty area of a track draws a time range ([Section 6.3](#k6-3)).

- With a keyboard connected, you can select several takes: hold Cmd and tap the takes. Edit \> **Select All** selects all takes.
}}- With the Control or Shift key held, a dragged take changes only its track; the time position stays unchanged. The ruler then shows "TIME LOCKED".
- When you drag, the take snaps to the grid ([Section 6.5](#k6-5)). With the Alt key held, it does not snap.
- Cmd+Up Arrow or Down Arrow moves the take to the neighboring track; with Shift a copy is made.
- Left Arrow or Right Arrow moves the selection by one frame, with Shift by one second.
- A take with a locked position cannot be moved ([Section 6.6](#k6-6)).

{{### 6.2 Cutting, deleting, copying

}{### 6.2 Cutting, deleting, copying

With your finger, touch and hold a take: **Split here** splits it at this point, and you also find Delete, Mute and the other commands there. Cut, Copy, Paste and Delete are in the main menu under **Edit** as well. With a keyboard connected, these keys apply:

}}| Command                                                   | Shortcut            |
|-----------------------------------------------------------|---------------------|
| Split at the playhead or cut out the selection            | Cmd+E               |
| Cut                                                       | Cmd+X               |
| Copy, Paste                                               | Cmd+C, Cmd+V        |
| Delete                                                    | Delete or Backspace |
| Duplicate                                                 | Cmd+D               |
| Mute region                                               | M                   |
| AutoCut (cut out silence)                                 | S                   |
| Trim start to playhead, Trim end to playhead | Q, W |
| Store selection in bin 1 to 9 ([section 6.11](#k6-11)) | Cmd+Alt+1 to 9 |
| Undo, Redo                                                | Cmd+Z, Cmd+Shift+Z  |

- **Copy** and **Cut** act on a time range if one is selected, otherwise on all selected takes. From a time range only the piece inside the range is taken. Several takes keep their position relative to each other, also across several tracks.
- **Cut** and **Delete** remove the piece in the time range. The gap remains, nothing moves up. If no time range is selected, {{Delete deletes the selected takes.}{the command deletes the selected takes.}}
- **Paste** inserts the content at the start of the selected time range, otherwise at the playhead. The target track is the top track of the time range, otherwise the selected track, otherwise the track of the selected take. Content from several tracks fills the visible tracks below in the same order. Pasted content overwrites what lies underneath. If there are not enough tracks, the app reports "Not enough tracks below the target track to paste".
- **Q** trims the take from its start to the playhead, **W** from the playhead to its end. Both act on selected takes under the playhead, otherwise on the take under the playhead in each selected track. Without Shuffle the gap remains, with Shuffle the track moves up ([Section 6.3](#k6-3)).

Split pieces get consecutive names, for example "Take 3-01" and "Take 3-02".

Right-clicking a take offers, among other things: **Rename ...**, **Replace audio...**, **Export region as file...** ([Section 12.10](#k12-10)), **Mute**, **Strip silence (AutoCut)**, **Remove selection**, **Keep only selection**, **Fade / Crossfade (F)**, **Split here**, **Arm stretching - then drag the edge**, the clip gain commands ([Section 6.8](#k6-8)), **Bleep** and **Disguise voice** ([Section 6.14](#k6-14)), **Takes** ([Section 4.6](#k4-6)), **Spot...**, **Move to original time stamp**, **Find field recorder channels...**, **Lock position**, **Set sync point here**, the fade shapes, **Move take**, **Copy take** and **Delete**. Right-clicking an empty spot offers "Insert audio here...".

### 6.3 Time range across several tracks

If you drag on an empty spot of a track, a time range is created. If you drag up or down across further tracks at the same time, the range applies to all these tracks. You can also drag the yellow selection in a take across other tracks. It then becomes a time range across tracks. The range appears yellow over the full track height.

- A short click without dragging only sets the playhead.
{{- Shift-click extends the range up to the clicked position and track.
}{}}- Any other click clears the range.
- Hidden tracks are not part of the range.
- Start and end snap to the grid, with Alt they do not.

Right-clicking inside the range opens a menu with **Cut**, **Copy**, **Delete**, **Delete and move** and **Insert time**. The same commands are in the Edit menu.

**Delete and move** removes the time range from the whole project. Everything after it moves forward, on all tracks, even if the range was drawn over only some tracks. Takes, automation curves of tracks, groups, AUX buses, master and VCAs,{{ plugin automation,}{}} markers and chapters move along. A marker inside the removed range moves to its start.

**Insert time** is the counterpart. At the start edge of the range, silence the length of the range is inserted, also for the whole project. Takes that extend across the start edge are split there, the right part moves back. Automation, markers, chapters and the takes of the take list move along.

Each of the two commands is one undo step. The video does not move along, and the app points this out. If takes with a locked position lie after the start edge, the app does not carry out the command and reports "... locked regions would move - unlock them first". If no range is selected, it reports "Select a time range first - drag over the tracks". A yellow selection inside a take also counts as a time range.

**Shuffle:** The **SHUFFLE** button in the transport bar next to the grid button switches the Shuffle edit mode on and off, as does Edit \> **Shuffle**. When it is on, its text is blue. In Shuffle mode, **Delete** and **Cut** close the gap, **Paste** makes room, and **Q** and **W** trim without leaving a gap. Unlike **Delete and move**, only the affected tracks move up: for a time range its tracks, for selected takes their tracks. All other tracks, markers, chapters, groups and AUX buses stay where they are. When pasting, all target tracks move by the length of what was copied so that they stay in sync. A locked take after the edit prevents its track from moving. In a project with video the picture does not move, and the app points this out. Each command is one undo step. The setting is saved with the project.

### 6.4 Edit menu and Undo History

{{The **Edit** menu in the menu bar contains the same commands as the keys. Menu and keys trigger the same function.}{You open the **Edit** menu in the main menu (three lines at the top left).}}

- **Undo** and **Redo** name the step concerned, for example "Undo Move region". Steps without a name of their own are called "Untitled edit".
- **Undo History** lists the steps numbered, the newest at the top. Clicking an entry undoes all steps up to and including this one. Below, under "{{Undone - click to redo}{Undone - tap to redo}}", are the steps that were undone. A click restores them up to this entry.
- **Cut**, **Copy**, **Paste** and **Delete** work as described in [Section 6.2](#k6-2). **Paste** is grayed out as long as nothing has been copied.
- **Delete and move** and **Insert time** are only active when a time range is selected ([Section 6.3](#k6-3)).
- **Select All** selects all takes.
- **Spot...**, **Lock position** and **Set sync point at playhead** act on the selected take ([Section 6.6](#k6-6)).
- **Snap to grid** switches the grid on and off ([Section 6.5](#k6-5)).
- **Bleep**, **Disguise voice** and **Bleep words...** replace passages with a beep or a disguised voice ([Section 6.14](#k6-14)).
- **Shuffle** switches the Shuffle edit mode on and off ([Section 6.3](#k6-3)).
- **Preview cut** plays up to the selected range, skips it and plays on ([Section 6.15](#k6-15)).
- **Group regions** and **Ungroup regions** join the selected regions or separate them again ([Section 6.15](#k6-15)).

### 6.5 Grid and snapping

{{In the transport bar, after the zoom rocker switches, is the grid button.}{In the lower row of the transport bar is the grid button.}} It shows the grid value: **FRM** for one frame, **SEC** for one second, **10 S** for ten seconds, **MIN** for one minute. When the grid is switched on, the lettering is blue, otherwise gray. A click opens the menu:

| Item                                              | Effect |
|---------------------------------------------------|--------|
| Snap                                              | Grid on or off |
| 1 frame (25), 1 second, 10 seconds, 1 minute      | Grid value. Moving, trimming, time ranges, the playhead, markers, fades and curve points snap to this value. The number after "frame" is the frame rate of the project. Choosing a value also switches the grid on. |
| Snap to regions and markers                       | The magnet: region edges, markers, range borders and the playhead pull when they are close by, even with the grid switched off. |
| Relative grid (keep the offset to the grid)       | When you move a region, it jumps in grid steps and keeps its offset to the grid. |

By default the grid is off and the magnet is on. Hold the Alt key to drag freely. When stretching it is the other way round: the edge moves freely and snaps with Alt. If a take has a sync point, the sync point snaps when you move the take, not the start of the take. The setting is saved with the project; projects from earlier versions behave as before.

### 6.6 Spot, lock position, sync point and original time

**Spot:** Right-click the take and choose **Spot...**, or use Edit \> **Spot...**, to open the "Spot region" window. Under **Start**, enter the new position in the format of the position counter and confirm with **OK**. If the take has a sync point, there is also the **Sync point** field. If you change this field, the sync point then lies at the time you entered. The spotted take overwrites what lies underneath at the new position.

**Original time (BWF time stamp):** An imported WAV or BWF file with a time stamp remembers the time of day at which its first sample was recorded. The file is placed at the playhead as before.

- The "Spot region" window then shows "Original time stamp:" with the time. The **Original time** button places the take there.
- **Move to original time stamp** appears in the take's right-click menu.
- The position is calculated from the start timecode of the project (**PROJECT...** button, [Section 15.3](#k15-3)). If the time stamp lies before the project start, the app reports "The original time stamp lies before the project start.", and the item is grayed out.

**Lock position:** **Lock position** in the right-click menu or in the Edit menu locks the take's position in time. A lock appears before the name. A locked take cannot be dragged, moved with the arrow keys, spotted or moved to its original time. Delete and move, Insert time and Reconform are not carried out as long as locked takes would have to move. Clicking **Lock position** again removes the lock. If several takes are selected and one of them is free, the command in the Edit menu locks all of them. If all are locked, it frees all of them.

**Sync point:** The sync point marks a particular place in the take, for example the start of a word. Set it by right-clicking at the desired place and choosing **Set sync point here**, or via Edit \> **Set sync point at playhead**. In the second case the playhead must lie inside the take. The sync point appears as a vertical line with a triangle at the top edge. It stays at its place in the audio, even if you trim the take. You remove it by right-clicking and choosing **Remove sync point**.

Spot, lock and sync point can be undone and are saved with the project.

### 6.7 Fades and crossfades

{{- **F key:** Mark a range at the start or end of a take and press F. A fade is created. If the selection spans the boundary between two takes, a crossfade is created.}{- **On the take:** Tap the take and drag the round dot next to the edge inwards. A fade is created.
- **From a selection:** Mark a range at the start or end of a take, touch and hold it and choose **Fade / Crossfade (F)**. If the selection spans the boundary between two takes, a crossfade is created.}}
- **Overlapping:** If you drag a take over another, a crossfade is created automatically over the overlap. If it lies completely inside another take, both edges get a 50 ms crossfade. You switch this function off under Settings \> Crossfade on overlap. The dragged take then overwrites the one below.
- You change the length of a crossfade {{by dragging the edges of the crossfade box.}{by tapping one of the two takes and then dragging the edges of the crossfade box.}}
- **Fade shape:** If a take has a fade, right-click and choose the curve under **Fade-in shape** or **Fade-out shape**: **Standard**, **Linear**, **Equal power**, **Exponential** or **Logarithmic**. With a crossfade the shape applies to both sides. Playback and export use the same shape, and the timeline draws it that way.

### 6.8 Clip gain

{{At the bottom left of each take is a small control. Dragging up or down makes the whole take louder or quieter, with Shift in fine steps. A double-click resets the correction.}{Tap the take and then the button with the dB value. In the window that opens, you make the whole take louder or quieter or reset the correction.}}

{{On the clip gain line in the take you set points with a click,}{With **Edit line** in the same window you unlock the clip gain line: you set points by tapping,}} drag them to the desired level and delete them with a double-click. This lets you make individual words louder or quieter. The line from the AUTO MIX and your own correction lie on top of each other as two layers. Right-click the take: **Reset clip gain correction** resets your own correction, **Remove AUTO MIX clip gain** removes the AUTO MIX layer.

**Normalize clip gain:** {{Right-click and choose}{Touch and hold the take and choose}} **Normalize clip gain...** to bring a take to a target value.

1.  Choose the **Method**: **Peak (dBFS)** or **Loudness (LUFS)**.
2.  Under **Target**, enter the value between -60 and 0. The suggestions are -1 dBFS and -23 LUFS. After that the window suggests the value you used last.
3.  If the clicked take belongs to a selection of several takes, the command acts on all of them. Under **Mode** you then choose **Each region individually** or **All regions together**. Together changes all takes by the same amount, so their level relationship is kept.
4.  Confirm with **OK**.

The take is measured as it sounds before the channel strip and fader, that is including the clip gain line. Fades are not counted. The result is written as your own correction, is then shown on the control and can be undone or removed with **Reset clip gain correction**. The AUTO MIX leaves it in place. Silent takes, or takes that are too short for a loudness measurement, are skipped. If the range of the clip gain line is not enough, the app reports "limited by the clip gain range".

The menu appears only in the waveform view of the track. In the Volume view, {{the right-click offers}{the context menu offers}} only resetting the automation.

### 6.9 Duplicating, hiding, making tracks inactive, track height

You find the following commands by right-clicking the track header.

- **Duplicate track** creates a copy with all settings and all takes directly below the track. The copy has the same name as the original with ".dup" at the end. The take list is not copied.
- **Make inactive** mutes the track, during playback, in the export and in the AUTO MIX. It is dimmed and labeled "INACTIVE". An inactive track cannot be armed. **Make active** reverses this. Both can also be undone {{with Cmd+Z}{with Undo}}.
- **Hide track** removes the track from the timeline. It is still heard. Below the track before it, a blue line shows that a track is hidden there. **Show all tracks** shows them again. The number of hidden tracks is shown in brackets.
- **Track height** sets the height of this one track: **Small**, **Medium**, **Large** or **Extra large**. **Shared height** follows the height of all tracks again ([Section 6.10](#k6-10)).

Hiding and track height only change the view and are not undo steps. All four settings are saved with the project.

### 6.10 Zoom and view

| Function                | Operation                                                                   |
|-------------------------|-----------------------------------------------------------------------------|
{{| Zoom the time axis      | Rocker switch on the left of the transport bar, Cmd+= and Cmd+Minus, Cmd+mouse wheel |
| Show the whole project  | 0 key                                                                       |
| Zoom to the selection   | Z key                                                                       |
| Height of all tracks    | Second rocker switch, Control+Alt+Up/Down Arrow, Alt+mouse wheel            |
| Height of one track     | Right-click the track header, Track height                                  |
| Enlarge the waveform    | Cmd+Alt+Up/Down Arrow, Shift+Alt+mouse wheel                                |
| To the start, to the end| Return, End                                                                 |
| Wind                    | Comma, period (1 second each)                                               |

}{| Zoom the time axis      | Pinch horizontally with two fingers (keyboard: Cmd+= and Cmd+Minus)         |
| Show the whole project  | View \> Zoom to fit the project (keyboard: 0)                               |
| Zoom to the selection   | View \> Zoom to selection (keyboard: Z)                                     |
| Height of all tracks    | Pinch vertically with two fingers                                           |
| Height of one track     | Touch and hold the track header, Track height                               |
| Scroll                  | Drag with two fingers                                                       |
| To the start, to the end| \|\<\< and \>\>\| buttons in the transport bar                               |

**More tracks at a glance:** If you drag the divider above the timeline all the way down, the tracks become flatter instead of moving out of view.

}}By default the **Loudness lane** appears below the tracks. It shows how loud the finished mix is over time ([Section 12.12](#k12-12)).

### 6.11 Media bin

**MEDIA** in the header bar opens the media bin (media list). It contains all the material of the project in the groups IMPORTED, VIDEO SOUND, RECORDINGS and UNUSED.

- **IMPORT** {{brings files into the bin}{brings a file into the bin}}, but not yet onto a track. Possible formats are WAV, BWF, AIFF, FLAC, OGG, MP3, M4A, AAC and CAF. Imported files keep their original name.
{{- **Previewing:** Rest the mouse pointer on a row for a moment or use the arrow keys. The space bar starts and stops, Esc ends.}{- **Previewing:** Tap a row. Tap it again to stop.}}
- **Placing:** A double-click puts the file on the selected track at the playhead. {{Alternatively, drag the file into the timeline.}{Or drag the file sideways with your finger and then onto a track. Swiping up or down scrolls the list.}}
- Regions are listed indented under their file. A click shows the region in the timeline; when dragging, only this region is placed.
- **Right-click:** Import to the selected track,{{ Show in Finder,}{}} Remove from media list, Remove unused.

**Bin 1 to 9 and favorites:** {{Cmd+Alt+1 to 9 (also Edit \> **Store selection in the bin**) stores}{Edit \> **Store selection in the bin** (keyboard: Cmd+Alt+1 to 9) stores}} the timeline selection as a copy in bin 1 to 9, exactly like copying: one region, several regions or a time range across several tracks. The original stays, and so does the clipboard. The bins are at the top of the media bin. A double-click inserts the entry at the playhead from the selected track onwards and follows the **SHUFFLE** switch like pasting; undo takes it back in one step. Right-click: Insert at the playhead, Rename, Add to favorites, Remove from the bin. A right-click on the heading renames the group. Only the excerpt is stored, with name, level, fades, clip gain correction and text, inside the project. **FAVORITES** are available in every project; a removed favorite takes its files with it. Bin entries cannot be dragged onto the timeline.

It also works without the bin: {{select a track and press the I key. The chosen file is inserted at the playhead.}{tap **IMPORT** in the track header. The chosen file is placed on this track at the playhead.}}

### 6.12 Find field recorder channels

For reports and documentaries, a field recorder often records alongside the camera, for example lavalier microphones and boom as multichannel BWF. voyzSESSION PRO finds the matching channels for a take via the BWF time stamp and creates them as tracks of their own.

1.  Right-click the take and choose **Find field recorder channels...**. The item only appears for takes with a BWF time stamp ([Section 6.6](#k6-6)). For stretched takes it is grayed out.
2.  In the "Choose the folder with the field recorder files" window, specify the folder. The app searches it including subfolders in the background. You can cancel the search.
3.  WAV and BWF files whose recording time covers at least half of the take are found. The "Field recorder channels" window shows the name of each file with tape, scene and take, and below it a check box for each channel with the channel name from the file. If a name is missing, it shows "File channel 1" and so on.
4.  Check the channels you want and click **Create tracks**.

Each chosen channel becomes a mono track directly below the take's track. Its region covers exactly the time span of the take and lies on it with sample accuracy. The audio is saved with the project. The whole action is one undo step. Files with a sample rate different from the project are left out with a message. If the app finds no matching file, it reports "No field recorder file covers this region".

### 6.13 Reconform: adapting the project to a changed edit

If the picture edit changes after you have already recorded, Reconform adapts the project to the new version. For this you need the picture EDL of the old and of the new version in CMX3600 format.

1.  Choose File \> **Reconform...**.
2.  First choose the old picture EDL, then the new one.
3.  The "Reconform" window summarizes the changes: how many picture events both versions have, how many sections move and how many of them change their order, how much was removed from the edit and how many places are new.
4.  Click **Apply**, or close with **Cancel** without changes.

Matching is done via the source material: tape, clip name and source timecode. Shortened, lengthened, deleted, inserted and rearranged scenes are therefore treated the same way.

- Takes, automation of all tracks and buses, markers and chapters move with their picture to the new place.
- Takes that lie across a changed edit point are split there.
- Material in sections that were removed from the edit is removed.
- Every new place in the edit gets a marker "New in edit". New lines have to be recorded there.
- Audio from the edit, that is the video sound and tracks from the video file, is not moved. Load the new version of the video afterwards, and its audio is fetched again.

Afterwards the app reports how many regions were moved, split and removed and how many markers are new. Reconform is a single undo step.

Requirements: the start timecode and frame rate of the project match the EDL (**PROJECT...** button). If the times do not match, the app reports "The EDL times do not fit the project start timecode - check it in the project window". If takes with a locked position are in the way, Reconform stops with a message. Reconform is not possible during a recording or while saving.{{ An AAF file as input is not supported yet.}{}}

### 6.14 Bleeping passages and disguising a voice

Single words or whole passages can be replaced with a beep or played back with a disguised voice. The app cuts the passage out and puts a new region in its place. Length and position stay the same. {{Cmd+Z undoes}{Undo reverses}} the step.

1.  Select the passage: words in the Script Editor, a time range, or one or more takes in the timeline.
2.  {{Right-click and choose}{Touch and hold the selection and choose}} **Bleep** or **Disguise voice**. For a selection in the timeline, the same commands are in the **Edit** menu.

**Disguise voice** offers six sounds: **Deeper**, **Higher**, **Strongly**, **Two voices**, **Robot** and **Whisper**.

**Bleep words...** searches for words in the transcript. Enter one or more, separated by commas. The list shows every match with its time and surrounding text; clicking a line jumps there. Whole words are ticked, parts of words are not. Only the button at the bottom right replaces the ticked passages. The command needs a transcript ([Section 5.2](#k5-2)).

In the transcript, a bleeped passage reads `[Beep]`, also in exported subtitles and texts.{{ In AAF and AES31, the replaced passage is silent in the audio file that is included.}{}}

Keep two points in mind if a passage must stay secret:

- The original recording stays in the project folder. Pass on the export, not the project.
- A disguised voice is harder to recognize, but not anonymous. Manner of speaking, dialect and choice of words remain.

### 6.15 Preview cut and region groups

**Preview cut:** Select what you want to cut out: a time range across the tracks, or one or more regions. {{Press **Alt+Space** or choose Edit \> **Preview cut**.}{Choose Edit \> **Preview cut** (keyboard: Alt+Space).}} Playback starts the PRE time before the range ([Section 4.2](#k4-2)), jumps over the range and plays on until you stop. All tracks jump. You hear how the cut sounds before you make it. Nothing in the project changes. If playback is already running, it starts again before the range.

**Group regions:** Select at least two regions, {{also on different tracks (Cmd-click), and press **Cmd+G** or choose Edit \> **Group regions**.}{also on different tracks (with a keyboard connected: hold Cmd and tap), and choose Edit \> **Group regions** (keyboard: Cmd+G).}} Two chain links appear before the name of every region in the group. Clicking one region of the group selects the whole group. These then act on all regions of the group:

- Moving, copying, pasting, duplicating (Cmd+D), deleting, nudging and spotting
- Trimming and extending at the edge, fades: all regions change by the same amount
- Stretching: if you arm stretching on one region and drag its edge, the whole group stretches by the same ratio. The opposite edge of the group stays in place.
- Splitting (Cmd+E): all regions under the playhead are split. What lies to the right of the cut forms a group of its own.
- Lock position and mute (M)

A pasted or duplicated copy of a group is a group again. {{**Cmd+Shift+G** or Edit \> **Ungroup regions**}{Edit \> **Ungroup regions** (keyboard: Cmd+Shift+G)}} dissolves the group of the selection. Grouping and ungrouping can be undone and are saved with the project.

## 7 Assist mode and AUTO MIX

In Assist mode, the app takes care of the mix. **AUTO MIX**{{ (or Cmd+M)}{}} processes the voice, lowers music and atmosphere under the speech and brings the mix to the loudness of the selected profile. After launch, Assist mode is active.

### 7.1 Preparation: profile, mix style and roles

Under **PROJECT...** \> Loudness profile you specify which standard you deliver to. The profile only determines the delivery: the target loudness, the highest permitted peak (true peak) and the normalization. How the mix sounds is determined by the mix style (see below).

| Group     | Profile                 | Loudness           | True peak         |
|-----------|-------------------------|--------------------|-------------------|
| TV/Radio  | EBU/ARD-ZDF             | -23 LUFS           | -1 dBTP           |
| TV/Radio  | ATSC A/85 (USA)         | -24 LUFS           | -2 dBTP           |
| TV/Radio  | ARIB TR-B32 (Japan)     | -24 LUFS           | -1 dBTP           |
| TV/Radio  | OP-59 (Australia)       | -24 LUFS           | -2 dBTP           |
| TV/Radio  | CST-RT-040 (France)     | -23 LUFS           | -3 dBTP           |
| Streaming | Podcast                 | -16 LUFS           | -1 dBTP           |
| Streaming | YouTube                 | -14 LUFS           | -1 dBTP           |
| Other     | Audiobook               | -18 LUFS           | -3 dBTP           |
| Other     | Studio 0 dB             | no loudness target | peak at 0 dBTP    |

**Mix style:** It specifies how AUTO MIX weights the tracks, independently of the loudness profile. You choose it with the button next to **AUTO MIX** in the transport bar or under **PROJECT...** in the **Mix style** row. A change can be undone.

| Mix style               | Bar button |
|-------------------------|------------|
| Report / magazine       | REPORT     |
| Trailer / promo         | TRAILER    |
| Documentary             | DOCU       |
| Sports / commentary     | SPORTS     |
| Podcast / talk          | PODCAST    |
| Audiobook / radio drama | AUDIOBOOK  |

The default is **Report / magazine**. The mix style sets the starting values, for example how far the bed sits below the voice. With **Trailer / promo**, music and effects lead, and the voice sits above them by a smaller margin. If the mix style is still at its default, the Podcast loudness profile switches it to **Podcast / talk**, and the app tells you so. If you then change to another profile, the mix style goes back, unless you chose it yourself.

With **Report / magazine**, **Podcast / talk** and **Trailer / promo**, the AUTO MIX lowers music and atmosphere under voice and production sound in two ways. A volume curve reduces the level, and dynamic EQ bands also lower the frequency range of the voice. As a result, the bass drops less than the mids. The bands listen to the AUX bus "Voice key", which the AUTO MIX creates for this purpose ([Section 8.6](#k8-6)). With the other mix styles, only the volume curve is used.

**Your own mix style:** If a mix style is basically right but you correct the same faders after every AUTO MIX, save that correction as your own mix style. It only keeps the level ratios between the roles, not the sound: EQ, compressor and the rest of the processing still come from the roles and from the mix style it builds on.

1. Choose the mix style closest to what you want and click **AUTO MIX**.
2. Move the faders until the balance is right, for example voice and production sound +2.5 dB, effects -2 dB.
3. Click the mix style button and choose **Save as own mix style...**. The window shows the average fader value per role; you can still change the values there. Enter a name and click **Save**.

In Assist mode the faders then go back by that value, usually to 0: that amount is now part of the mix style, and AUTO MIX applies it. In Manual mode the faders stay where they are; your own mix style takes effect at the next AUTO MIX in Assist mode.

Your own mix styles are listed under **Own mix styles** in the list of the button next to **AUTO MIX** and under **PROJECT...** in the **Mix style** row. The button then shows the name of the selected style. The project stores a copy of the values, so it sounds the same {{on another computer. **Show own mix styles in Finder** opens the folder with the files; from there you can pass them on to another computer or delete them.}{on another device. **Delete own mix style** in the same menu removes a mix style again.}} If you save under an existing name, the app asks whether to replace it.

Projects saved with the earlier profiles Trailer, Documentary, Sports, Podcast or Audiobook open with the matching loudness profile and the matching mix style.

Each track also needs a role. It tells the automatic mix what is on the track. You choose the role with the role button in the track header or in the mixer.

| Role                     | Abbreviation | Level relative to the voice      | Processing by the automatic mix                                                    |
|--------------------------|--------------|----------------------------------|------------------------------------------------------------------------------------|
| Voice                    | VOICE        | Reference level                  | The voice is processed and leveled                                                 |
| Production sound         | DIAL         | equally loud (0 LU)              | Leveled to match the voice, with its own voice chain                                         |
| Music                    | MUS          | 4 LU quieter                     | Lowered under voice and production sound                                           |
| Effects                  | FX           | 4 LU quieter                     | Lowered                                                                            |
| Atmosphere               | ATMO         | 14 LU quieter                    | Lowered                                                                            |
| Stadium                  | STAD         | 5 LU quieter                     | Level jumps are evened out, but the track is never lowered                         |
| IT premix                | IT           | about 2 LU quieter               | For a finished premix from the edit, behaves like "No role"                        |
| No role                  | ROLE         | about 2 LU quieter               | Lowered under voice and production sound, without sound processing                      |

New tracks have the role Voice. A mono playback track becomes a voice track with the menu item "Voice - make this a voice track". Without a voice track, the production sound leads: music and atmosphere are then lowered under it. Where no music plays, the atmosphere sits slightly higher.

### 7.2 Starting the AUTO MIX

1.  At least one recording must exist, and Solo must not be active.
{{2.  Press **AUTO MIX** on the right of the transport bar or Cmd+M.}{2.  Tap **AUTO MIX** on the right of the transport bar. Without a subscription, the **Subscription** page opens ([Section 1.4](#k1-4)).}}
3.  A progress window shows the individual steps: preparing, voice prep, compression & level, voice tone, bed & ducking, loudness. With **Cancel** you end the operation at any time.
4.  Then play the finished mix with **PLAY**.

Before the calculation, the app sets the faders of all tracks, groups and VCAs to 0 dB in Assist mode. This can be undone. If your own automation points have already been set on playback tracks, the app asks: **Recalculate**, **Keep mine** or **Cancel**.

**AUTO MIX** does not start during a recording ("Not while recording."), with Solo active ("Turn **SOLO** off before AUTO MIX.") or in Manual mode. In Manual mode, the export normalizes instead.

### 7.3 Result of the AUTO MIX

All decisions of the automatic mix can be viewed and changed:

- **Clip gain line of the voice:** The volume of the speech is evened out with a line on the take, within a range of up to 9 dB up or down. Your own correction lies above it as a second layer.
- **Ducking as volume automation:** The lowering of music and atmosphere under the speech is a curve in the volume automation of the respective track.
- **Values in the channel strip:** EQ, compressor, de-esser and the other modules are set to the calculated values. {{Right-click a button}{Touching and holding a button}} \> **View...** shows the module locked with these values.

Music, effects, atmosphere and production sound each have their own peak protection. It only engages if the finished file would otherwise exceed the true peak limit of the profile. A loud hit in the music therefore no longer pushes down the whole bed.

If **AUTO MIX** lights up blue, the saved mix no longer matches the project, for example after a new recording or an edit. Then press the button again.

After an update of the app, **AUTO MIX** can light up blue even for an unchanged project, because the calculation has changed. Then press the button again.

### 7.4 Settings in Assist mode

- The track faders can be moved. The faders of the VOICE group and the master are fixed in Assist mode (display **FIXED**).
- The buttons in the channel strip only switch modules on and off. The automatic mix takes care of the module settings.
{{- Insert slots for plugins are visible, but only active in Manual mode.
}{}}- You can view outputs, sends, groups and AUX buses, but change them only in Manual mode.

If you want to mix yourself, switch to Manual mode with **MANUAL**. The AUTO MIX mix is adopted completely as the starting point ([Chapter 8](#k8)).

## 8 Manual mode: mixer, channel strip, groups, master

In Manual mode, voyzSESSION PRO is a full-featured DAW and you do the mixing yourself. The app does not change any faders, monitoring plays without additional processing, and the export writes exactly what you hear into the file.

### 8.1 Switching to Manual mode

Click **MANUAL** in the transport bar. The switch also works during playback and is crossfaded without clicks.

The usual workflow: record in Assist mode and run **AUTO MIX**, then switch to Manual mode. Channel strip, modules, level lines and ducking are kept exactly as they last sounded. Afterwards you correct the passages you want to be different.

| Function                      | Assist                       | Manual                                                 |
|-------------------------------|------------------------------|--------------------------------------------------------|
| AUTO MIX button               | visible                      | hidden                                                 |
| Buttons in the channel strip  | on/off only                  | on/off, opens the module for editing                   |
{{| Insert slots (plugins)        | visible, inactive            | active                                                 |
}{}}| Automation                    | off (AUTO display in gray)   | Read, Touch, Latch, Write, Trim                        |
| VOICE and master faders       | fixed (FIXED display)        | free                                                   |
| Outputs, sends, groups, AUX   | view                         | edit                                                   |
{{| Polarity (Ø) and BYP          |}{| Polarity (Ø)                  |}} visible, not operable        | operable                                               |
| Saturate and reverb           | not audible                  | audible                                                |
| Normalization                 | always, by the AUTO MIX      | only with the "Normalize" checkbox in the export window|

If the mix clips in Manual mode, a limiter on the output protects your hearing. The app then reports that the export would clip. In that case, pull down the master fader or check "Normalize" when exporting.

### 8.2 Mixer

{{You open the mixer with **MIXER** in the header bar.}{You open the mixer with **MIXER** in the header bar. It is part of the subscription ([Section 1.4](#k1-4)).}} From left to right are the tracks, the groups (first VOICE and IT, then your own), the AUX buses and the VCAs. This area can be scrolled sideways. {{On the right, fixed in place, are the master and the CUE channel strip.}{On the right, fixed in place, is the master.

Above the channel strips are switches for their sections: **DSP**, **SENDS**, **INPUT / OUTPUT**, **AUTOMATION**, **PAN** and **LINK / VCA**. By default, Input / output and Link / VCA are hidden. The fewer sections you show, the larger the channel strips become.}}

Each track has a channel strip with the following sections, from top to bottom:

1.  **DSP buttons:** the nine built-in sound modules ([Chapter 9](#k9))
2.  **INPUT:** input of the interface. On the right of the heading is the **Ø** button for the polarity.
{{3.  **INSERTS:** five slots for plugins ([Chapter 10](#k10)). On the right of the heading is the **BYP** button.
4.  **SENDS:** five slots for sends to AUX buses ([Section 8.5](#k8-5))
5.  **OUTPUT:**}{3.  **SENDS:** three slots for sends to AUX buses ([Section 8.5](#k8-5))
4.  **OUTPUT:**}} destination of the track, selectable with a click ([Section 8.4](#k8-4))
6.  Automation mode ([Chapter 11](#k11))
7.  **PAN:** position in the stereo image, **BAL** for stereo tracks
8.  **LINK** and **VCA** ([Section 8.7](#k8-7))
9.  Fader with level meter, range minus infinity to +12 dB. The fader uses the full free height of the window.
10. **S**, **M**, record button and **I:** solo, mute, record enable, input monitoring
11. Role and name

In both modes the fader acts after the sound modules{{ and plugins}{}} of the track.

- **Ø** inverts the polarity of the track. It is the first stage of the channel strip, even before noise reduction. You can only switch it in Manual mode.
{{- **BYP** bypasses all plugins of the channel strip at once. Another click switches them on again. The button can only be operated in Manual mode, and only when a plugin is loaded.
}{}}- **I** corresponds to the I button in the track header ([Section 4.1](#k4-1)).{{ Alt-click acts on all tracks.}{}}
- {{**Solo safe:** Cmd-click **S**.}{**Solo safe** (with a keyboard connected): hold Cmd and tap **S**.}} Other solos then do not mute this track. The button shows (S).
- {{**Record safe:** Cmd-click the record button. The track then cannot be armed, not even with Alt-click, via the track header or on the control surface.}{**Record safe** (with a keyboard connected): hold Cmd and tap the record button. The track then cannot be armed, not even via the track header.}} The button shows its symbol in brackets.
- **Role:** Clicking the role at the bottom of the channel strip changes it, as in the track header.

Polarity, solo safe and record safe can be undone and are saved with the project.

Right-clicking a channel strip or an empty spot in the mixer gives you:

- **Channel strip view:** shows or hides sections in all channel strips. You can choose DSP buttons,{{ Inserts,}{}} Sends, Input / output, Automation mode, Pan and Link / VCA.
- **Show strip types:** shows or hides tracks, groups, {{AUX, VCA and master and cue individually}{AUX, VCA and master individually}}. **Show all** shows everything again. Hidden channel strips keep working.
- **VCA members follow the VCA** ([Section 8.7](#k8-7))

The app remembers these settings for all projects. In the context menu of a channel strip you also combine two mono tracks into one stereo track or split them again.

Next to the fader, a cyan bar shows the gain reduction of the compressor, with marks at 6 and 12 dB.

### 8.3 DSP buttons

Each channel strip has a grid of nine buttons. In reading order, it corresponds to the order in the signal path:

|                    |                       |                |
|--------------------|-----------------------|----------------|
| REPR Restoration   | NR Noise reduction    | EQ Equalizer   |
| TAME Resonance     | DES De-esser          | CMP Compressor |
| BRTH De-breath     | SAT Saturate          | REV Reverb     |

- Switching on opens the module, switching off closes it. If a module is already switched on, the first click only opens the window.
- **Changing the order:** EQ, TAME, DES, CMP, BRTH and SAT can be dragged to another position{{ like inserts}{}}. A blue asterisk indicates that the order has been changed. {{Right-click \>}{Touching and holding a button \>}} Standard order restores it. REPR and NR are fixed at the start, REV fixed at the end. These buttons carry a small dot.
- A gray button with the hint "Manual mode only" only takes effect in Manual mode.

Playback tracks (music, atmosphere, production sound and so on) have the same grid. All nine modules can be used on every track, also with the roles "No role" and "IT premix". On every track, SAT and REV only take effect in Manual mode. On playback tracks, REPR contains only De-Click, no De-Plosive.

The role determines which modules are switched on by default in Assist mode:

- With "No role" and "IT premix" all modules are off. The AUTO MIX does not switch any of them on either.
- **DES** is on only on voice and production sound tracks, **BRTH** only on voice tracks.
- You can switch on the **de-esser** on any track. On anything but speech it starts with ALLROUND, because SINGLE VOCAL only reacts to the sibilants of a voice ([Section 9.5](#k9-5)).
- **NR** is off on every track.

**Changing the role:** When a playback track gets a different role, EQ, CMP and DES take on the default setting of the new role in Assist mode. A button you have switched yourself stays as it is. If you change from another role to "No role" or "IT premix", EQ, TAME, DES and CMP are always switched off. In Manual mode the buttons stay as they are when the role changes. When a playback track becomes a voice track or the other way round, the modules start with the default setting in both modes; {{NR, REV, inserts and sends}{NR, REV and sends}} are kept.

### 8.4 Groups and outputs

Every track, every group and every AUX bus has an output. A group collects the tracks whose output points to it. An AUX bus is fed via sends ([Section 8.5](#k8-5)). Groups and AUX buses have the same channel strip: fader, automation mode, **S** and **M**,{{ five insert slots,}{}} sends, output, the **VCA** field and a grid with **EQ**, **TAME**, **CMP** and **REV** that is only active in Manual mode.

**VOICE and IT:** A new project has two groups. The voice tracks feed VOICE, all other tracks feed IT, that is the international sound mix without the voice. Both are ordinary groups: you can reroute and delete them like any other. In Assist mode the VOICE fader is fixed (display **FIXED**).

**Choosing the output of a track:** In the channel strip, click the field below **OUTPUT**, or choose **Output** in the context menu of the track header. You can choose:

- **Master**
- any group and any AUX bus
- **New Group** and **New AUX:** creates the bus and routes the track to it
- **No Output:** the track does not go into the mix.

Destinations that would create a feedback loop are locked and marked "(would create a feedback loop)". If the clicked track belongs to several selected tracks, the choice applies to all selected tracks. This way, **New Group** puts several tracks on a new group in one step. You change outputs only in Manual mode. In Assist mode the first item, **Edit in Manual**, switches to Manual mode. Every change can be undone.

**Group in group:** Groups and AUX buses also have a field below **OUTPUT**. With it you route a group into another group or an AUX bus. A bus with **No Output** is not heard in the mix.

**Role and output:** A new track follows the group of its role. If you change the role of a track that fed the group of its previous role, the output changes to the group of the new role. An output you chose differently stays.

**S and M on groups and AUX buses:** **M** mutes the output and the sends of the bus. **S** solos the bus. The tracks and buses that feed it stay audible.

**Renaming and deleting:** Clicking the name of a group or AUX channel strip opens a menu with **Rename Group...** or **Rename AUX...** and **Delete Group** or **Delete AUX**. Deleting only works in Manual mode. VOICE and IT can be renamed and deleted in the same way. If the bus is still in use, a confirmation names the outputs, sends and sidechains that point to it. After deleting, these outputs are set to **No Output**. The tracks concerned are therefore silent until you choose a new output. Sends and sidechains to the bus are removed. Undo (Cmd+Z) brings everything back, including a deleted VOICE or IT group. New tracks of a role whose group is missing feed the master.

A project can have up to 32 groups and AUX buses of your own. VOICE and IT do not count.

### 8.5 AUX buses and sends

A send branches off part of a track's signal to an AUX bus, in addition to the output. A typical example is a shared reverb: several tracks send a portion to an AUX bus {{that carries the reverb, as **REV** or as a plugin.}{on which the reverb **REV** is switched on.}}

**Creating a send:** In the **SENDS** section, click an empty slot. The menu shows the AUX buses and your own groups as well as **New AUX**. A new AUX bus is called "AUX 1", "AUX 2" and so on and feeds the master. Then the send window opens. A new send starts at -inf, so that nothing changes in the sound until you raise it.

**Operation on the slot:** The slot shows destination and level. A leading P stands for pre-fader. Dragging up or down changes the level. Below -60 dB the send jumps to -inf.{{ Alt-click sets it to 0 dB, a click opens the send window.}{ Tapping the slot opens the send window.}}

| Element           | Function                                                                        |
|-------------------|---------------------------------------------------------------------------------|
| Level             | -inf to +12 dB, double-click sets 0 dB                                          |
| Pan               | Position in the stereo image of the destination, only when "Pan follows track" is off |
| Pre-fader         | Tap before the track fader. Off by default (after the fader).                   |
| Pan follows track | The send takes over the pan of the track. On by default.                        |
| Mute send         | Mutes the send                                                                  |
| Destination...    | Choose a different bus                                                          |
| Remove send       | Deletes the send                                                                |

A pre-fader send also falls silent when the track is muted. In Assist mode the window shows the values locked, with the **Edit in Manual** button. Changes to sends can be undone.

**Sends on buses:** Groups and AUX buses also have {{five send slots}{send slots}}. Their destination can be any other group and any other AUX bus, including VOICE and IT.

### 8.6 Sidechain

With a sidechain, {{a plugin or an EQ band reacts}{an EQ band reacts}} to a signal other than its own. An example: the music only gives way when someone speaks. The source is always the signal that feeds an AUX bus or a group of your own. A typical sequence:

1.  On the voice track, create a send with **New AUX** and raise it.
2.  Set the output of the new AUX bus to **No Output**. It is then not heard in the mix and serves only as a source.
3.  {{In the plugin or the EQ band}{In the EQ band}} of the music track, choose this AUX bus as the sidechain.

{{**Plugins:** In the window of a plugin on a track, the **Sidechain** line is at the top. There you choose **No sidechain** or a bus. If the plugin has no sidechain input, the selection is locked. Buses that would create a feedback loop are locked and marked "(would create a feedback loop)". The choice can be undone.

}{}}**EQ bands:** Bells and shelves in the EQ module of a track have the **SC** button. It chooses what the band's detector listens to: **Own band signal** or a bus. The sidechain works together with **DYN** ([Section 9.3](#k9-3)). In the **ANALYZER** menu, the **SC** item shows the spectrum of the sidechain as a dashed line in the color of the band, on the same scale as the threshold. You set **SC** only in Manual mode. Groups, AUX buses and the master do not have this button.

If a bus is deleted, {{all plugins and EQ bands that listen to it lose their sidechain. For EQ bands, **DYN** is switched off as well.}{all EQ bands that listen to it lose their sidechain. **DYN** is switched off as well.}}

**Voice key of the AUTO MIX:** With the mix styles **Report / magazine**, **Podcast / talk** and **Trailer / promo**, the AUTO MIX creates the AUX bus "Voice key" without an output if the project contains music or atmosphere. All voice and production sound tracks feed it via a pre-fader send at 0 dB. On music and atmosphere tracks the AUTO MIX sets up four dynamic bells in the EQ module at 500 Hz, 1 kHz, 2 kHz and 4 kHz that listen to this bus. The bands complement the ducking in the volume automation ([Section 7.1](#k7-1)). Effects tracks do not get such bands, nor do tracks whose automation you leave in place with **Keep mine**. In Assist mode you view the bands by right-clicking **EQ** \> **View...**, in Manual mode you can change them. With a different mix style the next AUTO MIX removes the bands. The AUX bus stays until you delete it.

### 8.7 VCA and links

**VCA:** A VCA fader changes the volume of several channel strips together but carries no audio itself. Its level and its automation are added to the fader of each member. Members can be tracks, groups and AUX buses.

- **Assigning:** In the channel strip, click the **VCA** field and choose **No VCA**, an existing VCA or **New VCA**. A new VCA is called "VCA 1", "VCA 2" and so on. A project has up to eight VCAs.
- **VCA channel strip:** It sits after the AUX buses and has a fader, **S**, **M** and automation mode. The number of members is shown above the fader. **S** and **M** act on all members. Right-click to choose **Rename VCA...** or **Delete VCA**. After deleting, the members sound without the share of the VCA.
- **VCA members follow the VCA:** You find this item in the context menu of the mixer. By default it is switched on. The fader of a member then shows the sum of its own value and the VCA, and dragging it changes its own value. If the item is off, the fader stays at its own value, and a mark shows the sum. At the end of the fader travel and with a VCA at -inf, this also applies with the item switched on.
- **Timeline:** In the Volume view of a member, a blue line labeled VCA shows what acts in the end: own curve, VCA value and VCA curve. It is for display only. You edit your own curve.
- If the VOICE group is a member of a VCA, that VCA's fader is fixed in Assist mode, like the VOICE fader.

**Links:** A link connects tracks so that volume, mute, solo and record enable react together. In the channel strip of a track, click the **LINK** field and choose **No link**, an existing link or **New link**. A new link is called "Link 1", "Link 2" and so on. A project has up to 16 links. In the **Settings of ...** submenu you find **Link active**, **Link volume**, **Link mute**, **Link solo**, **Link record**, **Rename link...** and **Delete link**.

- The faders move relatively: each member changes by the same dB value.
- {{Hold Control to suspend the link for a single operation. }{}}**Suspend all links (clutch)** switches all links off temporarily. The clutch is not saved.
- Links act {{in the mixer, in the track header and on the MCU control surface}{in the mixer and in the track header}}. A track with record safe is not armed via a link either.

### 8.8 Master

The master is the sum that is exported.

- Master fader with automation.
- **PRE-GAIN** (up to 24 dB up or down) before the fader. This is where the AUTO MIX puts its level correction, so that the fader sits at 0 dB after switching to Manual mode. Dragging changes the value, Shift allows fine steps, a double-click sets it to 0.
- **EQ** and **CMP** (bus compressor), only in Manual mode.
- **Meters:** peak level left and right, and loudness in LUFS as momentary, short-term and integrated value. The large LUFS I value appears green if it deviates from the target by no more than 1 LU, orange up to 3 LU and red above that.
- **LRA**: the loudness range, that is, how much the loudness varies over the program.
- **CLIP** indicator: lights up after clipping. A click on the channel strip resets it.
- **MONO** and **DIM** at the bottom of the master channel strip: **MONO** plays the mix over the speakers in mono (L+R), **DIM** lowers the speakers by 20 dB. Both act only on the speakers, not on the export or the level meters, and are not saved.

{{The separate **CUE** channel strip feeds the headphone path (**HEADPHONES**) and has one insert slot.

}{}}## 9 The sound modules

Each of the nine sound modules has its own window. All windows are built the same way, so that you find your way around every module right away. The display is based on the same values that monitoring and export use for their calculations.

**Window layout**

- **Header:** on the left the on/off button, next to it the name of the module and the name of the track. Then follows the state with a colored dot. On the right, depending on the module, are the preset menu, further menus and **Reset to AUTO MIX**.
- **Graphic:** shows what the module does. The effective curve is bright, measured data (spectrum, level history) appears as a blue-violet area, gain reduction in cyan. Bands and sections have their own colors. To the right of the graphic, many modules have level meters, for example IN, OUT and GR.
- **Chip bar** below the graphic: operating modes, listen buttons and, in some modules, a button with a dB value that sets the display range of the graphic. An info line names the latency and the fixed properties of the module.
- **Control bar:** the controls in groups with headings, for example LEVEL, TIME and OUTPUT.

The labels of the controls, switches, tabs and groups are in English in every language. State, legends, hints and menus appear in the language of the app.

**State in the header**

- "Values from AUTO MIX" (blue dot)
- "Edited (differs from AUTO MIX)" (orange dot)
- "No AUTO MIX yet - showing playback"
- "Not analyzed yet - record a take or run AUTO MIX"
- "Assist: read only - edit in Manual"

**Reset to AUTO MIX** restores the values of the automatic mix. EQ, COMP, DE-ESS, TAME and SATURATE have this button.

**Operation**

- You adjust controls by dragging vertically. In EQ, COMP, DE-ESS, TAME and SATURATE, a click without dragging opens a field in which you type the value.
- The windows stay in front of the main window, also during playback. You can resize them, only the reverb window has a fixed size.
- {{Cmd+Z, Cmd+Shift+Z, Cmd+S and the space bar also work}{With a keyboard connected, Cmd+Z, Cmd+Shift+Z, Cmd+S and the space bar also work}} when a module window is in front.

**In Assist mode**, right-clicking the button in the channel strip \> **View...** opens the module locked. The controls are dimmed and show the values that monitoring uses. Below the module it says "Set by **AUTO MIX**" and "Assist: view only". The **Edit in Manual** button switches to Manual mode and unlocks the module. For EQ and COMP on groups and the master, the hint reads "Groups and master: works in Manual mode only".

**Presets** (EQ, DE-ESS, TAME, SATURATE, REPAIR and REVERB): The button shows the name of the preset that the setting corresponds to. After a change an asterisk follows it. The menu contains the factory presets by category, {{plus "User", "Save preset..." and "Show preset folder". User presets are stored in `~/Library/Application Support/voyzSESSION/Presets/`.}{plus "User" and "Save preset...". You remove one of your own presets there with **Delete preset**.}} Presets cannot be loaded in Assist mode. The compressor has its own preset menu (see [9.6](#k9-6)), NR and DE-BREATH have no presets.

### 9.1 REPR: Restoration (De-Click and De-Plosive)

De-Click removes clicks and lip smacks, De-Plosive lowers popping sounds on P and B below 240 Hz. The window is called REPAIR.

[[IMG:repr.png|The REPAIR module with De-Click and De-Plosive]]

At the top the graphic shows the whole track and below it a magnifier around the playhead. Detected clicks appear as dots above the waveform. The legend distinguishes "Recording" and "Removed by de-click" (cyan). The info line names the latency (0 ms) and the number of repaired clicks, also per minute.

The control bar has two groups, each with its own on/off button in the heading: **DE-CLICK** and **DE-PLOSIVE**.

| Control        | Range       | Default          | Function                                                               |
|----------------|-------------|------------------|------------------------------------------------------------------------|
| SENSITIVITY    | 0 to 10     | 4                | How many clicks are detected, more also means quieter clicks           |
| FREQUENCY SKEW | -10 to +10  | 0                | Shifts detection and repair toward lower or higher frequencies         |
| CLICK WIDENING | 0 to 10 ms  | 4 ms             | Extends the repair around each click, for clicks with a decay          |

A double-click resets a control to its default{{, hold Shift to drag finely.}{.}} **CLICKS ONLY** plays only what De-Click removes. This only acts during playback and never in the export. De-Plosive works live and without latency with fixed settings. It only acts on voice tracks.

REPAIR has no factory presets, but you can save your own. In Assist mode De-Click does not work on voice tracks. The state there reads "Assist: fixed settings, switch with REPR". In Manual mode you switch De-Click and De-Plosive in the module.

### 9.2 NR: Noise reduction

NR removes steady background noise such as fans, hum or room noise. A neural network separates voice and noise.

[[IMG:nr-2.png|The NR module with the AMOUNT knob]]

As in all modules, the on/off button is on the left of the header. The state reads "Runs live in playback and export", "NR is off - switch it on at the top left", "No NR while monitoring the input (armed track)" or "Starts with playback".

During playback the graphic shows the spectrum: the input as a line, the output as an area and what is removed in cyan. Without playback it says "Start playback to see the levels".

The **REDUCTION** group has a single control, **AMOUNT** (0 to 100, default 100). A double-click sets it to 100{{, hold Shift to drag finely.}{.}} The change takes effect immediately in monitoring.

NR is available on all tracks, on voice tracks and on all playback tracks. It is switched off by default, and the AUTO MIX does not switch it on either. In Assist mode the NR button only switches NR on and off, in Manual mode it opens the module.

### 9.3 EQ: Equalizer

The EQ changes the sound of a track, for example to make a voice brighter or warmer or to lower booming frequencies.

[[IMG:eq.png|The EQ module with analyzer, bands and dynamics controls]]

Besides the usual elements, the header contains the preset menu and the **ANALYZER** button. Below the graphic are nine band buttons with frequency and gain: Low cut (high-pass, 20 Hz to 1 kHz, 12 dB/oct), Bell 1 to Bell 5, High shelf, High cut (low-pass, 1 to 20 kHz, 12 dB/oct, off by default) and Air (shelf, 8 kHz, off by default). A "D" on the band button indicates a dynamic band, an "S" a soloed band. You can drag band points in the graphic.{{ The mouse wheel over a point changes the Q.}{}} The graphic draws each band curve thin and the overall curve bright. On the right, IN and OUT show the level before and after the EQ.

The control bar applies to the selected band. **BAND** group:

| Control   | Range                                                     |
|-----------|-----------------------------------------------------------|
| FREQ (Hz) | Frequency in Hz                                           |
| GAIN (dB) | -18 to +18 dB                                             |
| Q         | Bells 0.15 to 14, shelves 0.1 to 10, cuts 0.3 to 4        |

In addition there are the band's on/off button and **SOLO**. {{SOLO (or Alt-click on a band point, as long as you hold it) plays}{SOLO plays}} only the frequency range of this band. This also works in Assist mode and never affects the export.

**DYNAMICS** group: Bells and shelves can be made dynamic with **DYN**. The band then reacts to the level and, for example, lowers a frequency only when it becomes too loud. Controls: **RANGE** (-24 to +24 dB), **THRESHOLD** (-80 to 0 dB), **ATTACK** (0.1 to 500 ms), **RELEASE** (5 ms to 5 s). With **AUTO** the release time adapts to the material, and the RELEASE control is then idle.

**Sidechain:** With **SC** the dynamic band listens to an AUX bus instead of its own signal. The menu offers "Own band signal" and the existing AUX buses. A bus that would create a feedback loop is locked and marked "(would create a feedback loop)". Without an AUX bus it says "No AUX bus". SC works together with DYN. The line next to the controls then reads, for example, "Detector listens to ... (sidechain)". In the analyzer the level of the sidechain appears as a dashed line in the color of the band, labeled SC. Sidechain is available on tracks, not on groups and the master. {{Chapter 8}{[Section 8.5](#k8-5)}} describes how to create an AUX bus.

**Analyzer:** It shows sixth-octave band levels. The **ANALYZER** menu offers:

- Display: **POST** (after the EQ), **PRE+POST** (before the EQ as a line, after the EQ as an area, boost bright, cut in cyan), **OFF** and **SC** (line of the sidechain).
- Resolution: Low (1024) to Maximum (8192).
- Speed: Very slow to Very fast.
- Range: 60, 90 or 120 dB.
- Tilt: OFF, 3.0 or 4.5 dB/oct.
- Freeze (hold peaks). A blue bar on the button shows that Freeze is on.

The legend at the bottom left of the graphic names what is currently displayed.

### 9.4 TAME: Resonance

TAME detects disturbing, harsh or booming individual tones and lowers them only at the moment they occur.

[[IMG:tame.png|The TAME module (resonance)]]

The graphic shows the input spectrum as an area (frequency axis at the top). The reduction cuts into the area from above as valleys below the zero line. **MAX CUT** is shown there as a dashed line that you can drag by the handle on the left. "MAX" names the greatest reduction. In the header, two arrow buttons on the left of the preset field step through the presets.

**Sensitivity bands:** With up to eight bands you determine in which frequency ranges TAME works more or less strongly. Shapes: Low cut, Low shelf, Bell, Band pass, Band reject, Tilt, High shelf, High cut.

- Double-clicking an empty spot creates a band (Low cut at the left edge, High cut at the right edge, otherwise Bell). Double-clicking a band point switches the band on or off.
- Right-click an empty spot: "Add ..." with the shape. Right-click a band point: choose the shape, "Bypass band" or "Enable band", "Delete band".
- For the selected band a band panel appears in the graphic: on/off, the eight shapes, **FREQ**, **DEPTH** and, depending on the shape, **Q** or **SLOPE**, plus a trash can.{{ The mouse wheel over a point changes Q or SLOPE.}{}}

| Control         | Range          | Function                                                          |
|-----------------|----------------|-------------------------------------------------------------------|
| DEPTH           | 0 to 10        | Amount of reduction                                               |
| DETAIL          | 0 to 10        | How finely individual tones are separated                         |
| ATTACK, RELEASE | 0 to 10        | Attack and release time                                           |
| TILT, LO and HI | 0.1 to 10      | DETAIL, ATTACK and RELEASE separately for low and high frequencies |
| MAX CUT         | OFF to 24 dB   | Maximum reduction                                                 |
| WET TRIM        | -18 to +18 dB  | Level of the processed signal                                     |
| MIX             | 0 to 100       | Share of the processed signal                                     |
| OUT             | -18 to +18 dB  | Output level                                                      |

The groups are called AMOUNT (DEPTH, DETAIL), TIME (ATTACK, RELEASE), TILT, SCALE (MAX CUT, WET TRIM) and OUTPUT (MIX, OUT).

Chip bar: **SOFT** / **HARD** (gentle or strong operation), **BYPASS** (like the on/off button), **DELTA** (plays only what is removed), **LOW LATENCY** and the display range. The info line names the latency. Without LOW LATENCY it can carry the addition "low latency while the track is monitored".

There are 15 factory presets in the categories General, Speech, Mix and Music, for example "Voice - starting point".

### 9.5 DES: De-esser

The de-esser softens harsh S, SH and Z sounds without making the voice sound dull. The window is called DE-ESS.

[[IMG:deesser.png|The DE-ESS module]]

The chip bar below the graphic holds the switches **SINGLE VOCAL** / **ALLROUND** (single voice or mixed material) and **WIDE** / **SPLIT** (lower the whole signal or only the harsh frequency range).

The graphic has two parts. On the left, **DETECTOR BAND** shows the frequency range the de-esser reacts to (with SPLIT: DETECTOR BAND - SPLIT REDUCTION). You can drag the limits there. On the right is the level history: detector level as an area, input as a line, reduction in cyan. The threshold is a line that you can drag. To the right of it, DET and GR show the detector level and the reduction.

| Control   | Range                    | Function                           |
|-----------|--------------------------|------------------------------------|
| THRESHOLD | -INF to 0 dB             | Threshold                          |
| RANGE     | 0 to 24 dB               | Maximum reduction                  |
| HIGH-PASS | 2 to 20 kHz              | Lower limit of the detector band   |
| LOW-PASS  | 2 to 20 kHz              | Upper limit of the detector band   |
| LOOKAHEAD | 0 to 15 ms, ON or OFF    | Acts slightly before the S sound   |

The groups are called LEVEL, DETECTOR and TIME. **TRIGGER** and **REMOVED** at the top of the left graphic play the signal the de-esser reacts to, or what is removed. While you listen, the corresponding hint appears in the graphic. The info line names the latency currently in effect. In Assist mode RANGE follows the measured voice on voice and production sound tracks; on all other tracks RANGE is fixed at 2 dB. By default the de-esser is switched on in this mode only on voice and production sound tracks. There are eight factory presets in the categories Voice and Mix, for example "Male voice - wide band".

### 9.6 CMP: Compressor

The compressor evens out loud and quiet passages so that the voice sounds even and present. The window is called COMP.

[[IMG:comp.png|The compressor module with characteristic curve and level history]]

In the chip bar below the graphic you choose the mode: **SMOOTH** (soft, based on the average level), **CLEAN** (peak-oriented, for speech) or **BUS** (peak-oriented, stereo-linked, for groups and master). The info line next to it describes what is fixed in the chosen mode.

On the left the graphic shows the characteristic curve (TRANSFER CURVE). On the right runs the level history: input as an area, output as a line, gain reduction in cyan. The threshold is a line with its value and can be dragged in the graphic. On the right, IN, OUT and GR show the levels.

| Control   | Range                  | Function                         |
|-----------|------------------------|----------------------------------|
| THRESHOLD | -60 to 0 dB            | Level above which compression takes place |
| RATIO     | 1:1 to 100:1           | Strength of compression          |
| KNEE      | 0 to 24 dB             | Soft or hard onset               |
| RANGE     | 0 to 60 dB (60 = OFF)  | Maximum gain reduction           |
| ATTACK    | 0.1 to 250 ms          | Attack time                      |
| RELEASE   | 5 ms to 2.5 s, AUTO    | Release time                     |
| HOLD      | 0 to 500 ms            | Hold time before the release     |
| MAKEUP    | -12 to +24 dB, AUTO    | Compensates for the gain reduction |
| MIX       | 0 to 100 %             | Share of the compressed signal   |

The groups are called LEVEL, TIME and OUTPUT. HOLD and RANGE only act with CLEAN and BUS. With SMOOTH they show no value. **AUTO** below RELEASE adapts the release time to the material. With SMOOTH it moves between 0.75 and 1.5 times the set value, and the scale ends of the control show this range. **AUTO** below MAKEUP is available with CLEAN and BUS. The button shows the compensation in dB.

The preset button in the header names the preset that the setting corresponds to. If an asterisk follows it, ratio and threshold were measured from the voice. A preset sets mode, ratio, knee, times and mix, but not threshold and makeup. Factory presets for tracks: Speech - broadcast, Speech - gentle, Music - bus glue, Music - dense bed, Atmosphere - pad, Effects - catch peaks. For groups and master: Master - glue, Master - density, Master - peak control, Group - dialogue, Group - music. "AUTO MIX values" restores the setting of the automatic mix.

### 9.7 BRTH: De-breath

De-breath lowers breathing noises between sentences without changing the speech. Breaths are detected by their sound, not by volume alone. The window is called DE-BREATH.

[[IMG:debreath-2.png|The DE-BREATH module with overview and magnifier]]

At the top the graphic shows the whole track and below it a magnifier around the playhead with the waveform before and after processing. The legend distinguishes "Recording", "Lowered" and "Unsure".

- Clicking a detected breath removes it from processing, another click adds it back.
- Clicking an uncertain breath lowers it.
{{- Hold the Alt key and drag across a breath to mark it by hand.

When the mouse moves over a breath, a hint names its state and what a click does.}{- With a keyboard connected: hold Alt and drag across a breath to mark it by hand.}}

Chip bar: the sensitivity steps on with each click: **NORMAL**, **THOROUGH** (also takes short and quiet breaths), **CAREFUL** (only lowers clear breaths). In Assist mode it is fixed at NORMAL. **BREATHS ONLY** plays only the breaths, only in monitoring and never in the export. The info line names the latency (0 ms) and, for example, "12 breaths found, 2 by hand, 1 unsure".

In the **REDUCTION** group, **RANGE** sets how far each detected breath is lowered (0 to 24 dB, default 12 dB). A double-click on the control opens an input field. The **HELP** group summarizes the operation.

De-breath acts where BRTH sits in the chain (standard: after the compressor). It acts during playback and export, but not during recording. The BRTH button is available on every track. In Assist mode it switches de-breath on and off; by default de-breath is switched on for voice tracks and off for playback tracks.

### 9.8 SAT: Saturate

Saturate adds saturation of the kind a tube or tape produces. The module only acts in Manual mode and is switched off by default. The window is called SATURATE.

[[IMG:sat-2.png|The SATURATE module with characteristic curve and spectrum]]

In the chip bar below the graphic you choose **TUBE** or **TAPE**, each combinable with **WARM**. On the left the graphic shows the characteristic curve (TRANSFER CURVE) and on the right the spectrum, the input (IN) as a line and the output (OUT) as an area. On the right, IN and OUT show the peak level. Above 0 dBFS the meter turns red.

| Control | Range          | Function                        |
|---------|----------------|---------------------------------|
| DRIVE   | 0 to 100       | Amount of saturation            |
| MIX     | 0 to 100       | Share of the saturated signal   |
| OUTPUT  | -24 to +24 dB  | Output level                    |

The groups are called AMOUNT (DRIVE, MIX) and OUTPUT. Below DRIVE it shows how much the level changes with a quiet signal, for example "Level +1.5 dB". The info line names the latency. There are nine factory presets in the categories General, Tube, Tape and Warm, for example "Clean" or "Tube - gentle color".

### 9.9 REV: Reverb

The reverb places a voice in a room, from a small voice booth to a large hall. It only acts in Manual mode and is the last link in the chain. A voice track becomes stereo from the reverb onward, and the reverb tail is included in the export. The window is called REVERB.

[[IMG:rev-2.png|The reverb module (REVERB)]]

The header holds the on/off button (like the REV button in the channel strip), the preset menu and **Save**. Save stores the current setting as a preset of your own.

The graphic shows the spectrum of the output and the curves of the bands. With the **DECAY TIME** and **POST EQ** tabs you choose which bands you edit. A click in the graphic creates a band. Each tab has up to six bands. A band has on/off, shape, **FREQ**, **Q** and

- with DECAY TIME **RATE**: changes the reverb time in this frequency range (shapes Bell, Low Shelf, High Shelf, Notch);
- with POST EQ **GAIN** and the slope: changes the sound of the reverb (shapes Bell, Low Shelf, Low Cut, High Shelf, High Cut).

| Control      | Range        | Default          | Function                            |
|--------------|--------------|------------------|-------------------------------------|
| DISTANCE     | 0 to 100 %   | 50 %             | Perceived distance of the voice     |
| BRIGHTNESS   | 0 to 100 %   | 50 %             | Bright or dark                      |
| CHARACTER    | 0 to 100 %   | 30 %             | Tonal color of the room             |
| SPACE        | 0.2 to 10 s  | 2.5 s            | Reverb time, size of the room       |
| DECAY RATE   | 50 to 200 %  | 100 %            | Speed of the decay                  |
| STEREO WIDTH | 0 to 120 %   | 70 %             | Stereo width                        |
| MIX          | 0 to 100 %   | 30 %             | Share of the reverb                 |
| PREDELAY     | 0 to 500 ms  | 0 ms             | Gap between voice and reverb        |

The groups are called ROOM (DISTANCE, BRIGHTNESS, CHARACTER), DECAY (SPACE, DECAY RATE) and OUTPUT (STEREO WIDTH, MIX). At the bottom are INPUT and OUTPUT (-60 to +12 dB), each with a PAN. There are 29 factory presets in the groups Ambience, Small, Medium, Large, Very Large and Voice, for example Vocal Booth, Narrator Polish and Radio Studio.

{{## 10 Plugins and insert slots

In the insert slots you load plugins from other manufacturers in the Audio Unit (AU, including AUv3) and VST3 formats. Instruments are not offered. Plugins are only active in Manual mode. In Assist mode the slots are visible, but have no effect.

Each track, each group, each AUX bus and the master have five slots each; the CUE channel strip has one. The plugins work in order from top to bottom and come after the built-in modules.

### 10.1 Inserting a plugin

1.  Click an empty slot. The selection opens, sorted by manufacturer.
2.  Choose the plugin. The plugin window opens immediately.

### 10.2 Operation at the slot

| Operation                       | Function                                                          |
|---------------------------------|-------------------------------------------------------------------|
| Click the name                  | Open the plugin window                                            |
| On/off icon or Cmd-click        | Bypass (skip the plugin)                                          |
| x when hovering with the mouse  | Remove the plugin (Cmd+Z restores it)                             |
| Right-click                     | Menu with Open editor, Bypass, Remove and Rescan plugins...       |

The **BYP** button on the right of the **INSERTS** heading of a track channel strip bypasses all plugins at once ([Section 8.2](#k8-2)). Plugins on tracks can listen to a sidechain ([Section 8.6](#k8-6)).

When a plugin window is in front, the app still passes the space bar (Play/Stop), the R key (record) and Home to the transport.

### 10.3 Plugin list and rescan

At launch, the app checks the installed plugins. Each plugin is tested in its own helper process. If a plugin crashes, it goes on a block list and does not endanger the app. After installing new plugins or a plugin update, choose **Rescan plugins...** in the slot menu. This also clears the block list, and plugins that no longer exist disappear from the list.

The delay (latency) of plugins is compensated automatically, also on groups, AUX buses and master and across all paths formed by outputs and sends.

}{}}## 11 Automation

Automation records control movements and plays them back on every playback. This way, for example, one passage automatically becomes quieter and another louder. Automation is available in Manual mode. In Assist mode, the AUTO button is shown in gray.

### 11.1 Automatable parameters

- Volume (fader) on tracks, groups, AUX buses, VCAs and master
- Pan
- Mute
{{- **Plugin parameters:** every control of a plugin that you move during writing, on tracks as well as on groups, AUX buses and master

The CUE channel strip has no automation.
}{}}
### 11.2 Automation modes

You choose the mode with the automation button in the channel strip. Names and behavior match the common DAWs:

| Mode          | Color      | Behavior                                                                                                                                  |
|---------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| READ          | gray       | Plays the curve. The fader can still be moved; a mark shows the value of the automation.                                                  |
| TOUCH         | light blue | Writes only while the control is touched. After releasing, it returns to the existing curve within 0.25 seconds.                          |
| LATCH         | dark blue  | Writes from the first touch and holds the last value until STOP.                                                                          |
| WRITE         | red        | Writes continuously from PLAY, even without touching. After one pass, the track switches to TOUCH automatically.                         |
| TRIM (add-on) | yellow     | Writes no absolute values but a correction of the existing curve, for example an entire ducking 2 dB lower.                              |

Mute automation: in **TOUCH** the mute button acts like a momentary button and mutes as long as it is pressed. In **WRITE** it writes from the start, in **LATCH** until STOP.

### 11.3 Automation in the timeline

In the track header you switch the view between Waveform and Volume.{{ Alt-click switches all tracks.}{}} In the Volume view you see the curve and {{can set, move and delete points (select and press Delete).}{can set and move points and delete them with a double-tap.}} The AUTO MIX ducking is also visible here as a curve.

The groups, the AUX buses and the master can each show a lane of their own below the tracks. These lanes are hidden by default. The **BUS** button above the track headers opens a menu in which you show or hide each lane individually. Your choice is saved in the project. In Manual mode you use the lane to edit the volume curve{{ or, via **Choose parameter ...**, a parameter of a plugin on the bus.}{.}} In Assist mode the lane only displays the volume curve. An asterisk after the name shows that the bus carries automation. A hidden lane keeps working. **Show all lanes** shows all of them.

The automation modes are saved with the project.

## 12 Export

With **EXPORT** in the transport bar you create the delivery files: the finished mix, optionally the voice as a separate file{{, the video with new sound or an MXF for broadcast operations.}{ or the video with new sound.}} All files go into their own delivery folder; existing files are not overwritten.

### 12.1 Workflow

1.  In Assist mode, run **AUTO MIX** ([Chapter 7](#k7)); in Manual mode, finish the mix.
{{2.  Press **EXPORT**. The export window opens.}{2.  Tap **EXPORT**. The export window opens. Without a subscription, the **Subscription** page opens; there you export the edited tracks without processing ([Section 1.4](#k1-4)).}}
3.  Enter a name for the delivery in the **Name** field. If it stays empty, the project name is used. Below it, the line "Folder and files:" shows what the delivery folder and the files will be called.
4.  Select which files are to be created ([Sections 12.2](#k12-2), [12.4](#k12-4) and [12.8](#k12-8)). If only part of the project is to be delivered, check the box in the **RANGE** group ([Section 12.7](#k12-7)).
5.  {{Click **EXPORT** or press Return.}{Tap **EXPORT**.}} If **Destination** is set to "Ask at every export", you now choose the destination folder; otherwise the app writes directly to the chosen destination.

Instead of exporting right away, you can collect several exports with **Add to queue** and have them carried out one after the other ([Section 12.9](#k12-9)).

The export window is divided into groups: **NAME AND DESTINATION**, **RANGE**, **VIDEO**, **AUDIO**, **FOR OTHER PROGRAMS** and **LOUDNESS**. If a check box is locked, the reason is shown next to it, for example {{"No video in the project", "Range set - audio only" or "Only with an MXF source".}{"No video in the project" or "Range set - audio only".}}

{{**Destination:** In the **Destination** row of the export window you choose "Ask at every export", one of the recently used destinations or **Choose folder...**, for example a folder on a server. The destination is saved in the project and therefore also in templates. If it cannot be reached at export time, for example because the server drive is not connected, or if write permissions are missing, the export stops with a message instead of putting the files somewhere else. The window then shows "Destination not reachable - is the server connected?".

}{**Destination:** In the **Destination** row of the export window you choose "Ask at every export" or **Choose folder...**, for example a folder in iCloud Drive, on a USB stick or in the app's own folder. The app remembers the folder even after a restart. If it can no longer be reached, for example because the USB stick is missing, the window says so; plug it in or choose the folder again. The destination is saved in the project.

}}A subfolder with the delivery name is created in the destination folder. The files are named, for example, `Beitrag_2026-11-19_v1_mix.wav` and `Beitrag_2026-11-19_v1_voice.wav`. With each further export the version number increases (v2, v3 and so on).

### 12.2 Audio

| Row                                        | Content                                                                                                | Default          |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------|------------------|
| Audio mix                                  | Finished mix (stereo or mono)                                                                                  | on, WAV 24-bit   |
| Voice stem                                 | Only the voice or voices, for example for a later remix                                                | off              |
| Every track individually (one file per track, before groups and master) | One file per track with the track's fader, pan and automation, but without groups, master and normalization. Format as for the voice stem | off |

{{Available formats: WAV, AIFF, AAC (.m4a), MP3, MP2 (.mp2), MP2 (.wav), FLAC and Opus.}{Available formats: WAV, AIFF, AAC (.m4a) and FLAC. Only the Mac version writes MP3, MP2 and Opus; for these, hand over the project to the Mac ([Section 15.9](#k15-9)).}}

| Setting                       | Options                                 | Restriction                                     |
|-------------------------------|-----------------------------------------|-------------------------------------------------|
| Sample rate                   | Project, 44.1, 48, 88.2 or 96 kHz       {{| MP2 and MP3 at most 48 kHz, Opus always 48 kHz  |}{|                                                 |}}
| Bit depth (WAV, AIFF, FLAC)   | 16-bit with dither, 24-bit, 32-bit float| FLAC at most 24-bit                             |
{{| Bitrate (MP3, AAC, MP2, Opus) | 128, 192, 256 or 320 kbit/s             | 384 kbit/s with MP2 only                        |}{| Bitrate (AAC)                 | 128, 192, 256 or 320 kbit/s             | Mono at most 256 kbit/s                         |}}

**Mono:** In the **Audio mix** row, choose **Stereo** or **Mono** to the right of the format. The mono file has one channel and contains the average of the left and right channel of the finished mix. Whatever sits in the center, such as the voice, plays as loud on two speakers as in the stereo mix. A meter that measures the file on its own shows 3 LU less than the target. The message after the export says so. Wide stereo parts lose level in mono. From a difference of 1 LU, the app reports how much quieter the mono mix is than the stereo mix.{{ Mono has lower bitrates: MP2 at most 192 kbit/s, AAC and Opus at most 256 kbit/s. According to its own requirements, Apple Podcasts accepts mono files only as MP3.}{}}

WAV files get a timestamp according to the BWF standard, based on the start timecode of the project.

**Every track individually:** The files are in the same delivery folder and carry the track number and track name, for example `Report_2026-12-04_v1_01_Voice.wav`. All files have the same length and start at the beginning of the timeline. You can therefore line them up directly in another program. The track files are not limited. If a track goes above 0 dBFS, the app reports after the export that track files are clipping. In that case choose WAV with 32-bit float for the voice stem.

{{The edit list for other DAWs is in the **FOR OTHER PROGRAMS** group ([Section 12.8](#k12-8)).}{The music report is in the **FOR OTHER PROGRAMS** group ([Section 12.8](#k12-8)).}}

### 12.3 Normalizing

The "Normalize to -23 LUFS (...)" checkbox brings the file to the target loudness of the profile and limits the peaks with a true peak limiter. The value in the label depends on the profile. With the Studio 0 dB profile, the file is instead normalized to a peak level of 0 dBTP.

- In Assist mode, the AUTO MIX already normalizes. The export outputs the finished mix.
- In Manual mode, normalization only takes place if the checkbox is checked. A line in the window states how far the file will then deviate from your monitoring.
- The checkbox only applies to the current export.
- You can also choose "Limit loudness range (LRA to 6 LU, multiband)". This option reduces large fluctuations in volume.

{{### 12.4 Video and MXF

In the **VIDEO** group you choose **Video (MOV/MP4)** or **MXF (broadcast)**. The option that matches the loaded video is active. The picture is kept unchanged and the new sound is inserted. If a range is selected ([Section 12.7](#k12-7)), both options are locked. You can stop embedding the video with **Cancel** in the progress window: the partly written video file is removed, the audio files already written stay.

For MXF there are additional settings:

- **Delivery profile:** EBU R128, US ATSC - IT 8, Stereo, DE ARD/ZDF - HDF01a, JP ARIB - RDD9, FR CST - AS-10. If normalization is switched on ([Section 12.3](#k12-3)), the loudness profile follows the delivery profile in the MXF export. The window then shows "Loudness profile follows the delivery profile: ...", and the normalization line already names the new target. The app switches the project's loudness profile accordingly during the export and names the change in the message after the export. You reverse the change with Undo. Take levels, AUTO MIX lines and region levels stay unchanged.
- **Track count:** 8 or 16 audio tracks. The delivery profiles JP ARIB - RDD9 and FR CST - AS-10 only allow 8 audio tracks. For them, the app switches to 8 and reports this.
- Preset for the audio tracks, for example "Mix 1+2, voice 7+8". Under "My presets" are your saved allocations.
- **TRACK ALLOCATION:** For each track (T1 to T8 or T16) you specify what is on it (mix L or R, voice, silent or a channel of the source). The label of a track is only a name and does not change its content.

With **Save allocation as preset...** in the list of presets you save the current allocation under a name. The track count and the content and label of each track are saved.

Next to the MXF, an allocation sheet (`<Name>_tracks.txt`) is created automatically that describes the actual track allocation.

}{### 12.4 Video

In the **VIDEO** group, choose **Video (MOV/MP4)**. The picture is carried over unchanged and the new sound is inserted. If a range is selected ([Section 12.7](#k12-7)), the option is locked. You can stop the embedding of the video with **Cancel** in the progress window: the unfinished video file is removed, the audio files already written are kept. Only the Mac version writes an MXF for broadcast operations.

}}### 12.5 Podcast: chapters and episode details

To start a new podcast, choose **FILE** \> **New from template** \> **Podcast (4 tracks, -16 LUFS)**. The project then has one track each for voice, production sound, atmosphere and music, the Podcast loudness profile and the Podcast / Talk mix style. The Script Editor is shown, video and prompter are hidden.

1.  Put the playhead at the start of the chapter and choose **Set chapter at playhead** in the **MARKER** menu below the timeline{{ (Cmd+Shift+Return)}{}}. This also works during playback.
2.  Enter a title: the chapter appears as a violet bookmark in the ruler. Clicking its label opens the title field, dragging the bookmark moves the chapter, and double-clicking the bookmark deletes the chapter. Chapters without a title are not exported. Add an image and a link in the Chapters window (**MARKER** \> **Edit chapters...**{{, Cmd+Shift+K)}{)}}.
3.  Under **PROJECT...** \> EPISODE, enter title, author, show, comment and cover. The cover must be square and 1400 to 3000 pixels in size, chapter images at least 600 pixels.

Under EPISODE, the export window shows the title and the number of chapters and tells you where they are written.{{ Only the MP3 format carries title, cover and chapters.}{}} Until the project has been saved, the window suggests the episode title as the file name. {{On export, the mix gets ID3 tags and chapters. In addition, a chapter file `<Name>-chapters.json` that follows the Podcasting 2.0 standard is created,}{The audio file itself carries title, cover and chapters only in the MP3 format, which the Mac version writes. But the export creates a chapter file `<Name>-chapters.json` that follows the Podcasting 2.0 standard,}} along with the chapter images. With three chapters or more, the export also writes `<Name>-youtube-chapters.txt` with timestamps and titles to paste into the video description on YouTube. The first chapter is listed at 00:00. YouTube requires at least three chapters of at least 10 seconds each. If a chapter is shorter, the file is not written, and the message after the export gives the reason. Chapters, the chapter file and the YouTube list are only created when the **Audio mix** is exported.

**Chapters from an MP3:** If you import an MP3 with chapters as the first material into an empty project, the app takes over the chapters with title, image and link, plus title, author and show. This lets you continue working on a finished episode. If the project already contains material, the chapters become markers.

### 12.6 Subtitles and transcript

You export subtitles in the Script Editor (**SCRIPT** button) with **TEXT EXPORT**. You can choose SubRip (.srt), WebVTT (.vtt), plain text (.txt) and JSON (Podcast 2.0). The same menu has two switches. **Speaker names** (on by default) writes the speakers' names into plain text and subtitles: in SubRip before the text whenever another speaker begins, in WebVTT as a speaker tag on each subtitle. Subtitles only name speakers when there is more than one. **Timestamps in the text** (off by default) puts the time in front of each paragraph of the plain text, for example `[00:01:35]`. The paragraphs are the same as in the Script Editor. Text from muted takes and tracks is left out of the file, also when a track is silenced by a solo on another track. The menu names the tracks concerned before you export.

### 12.7 Exporting only a range

Instead of the whole project you can export the range in the ruler ([Section 4.3](#k4-3)):

1.  Set a range in the ruler.
2.  In the export window, in the **RANGE** group, check "Only the range in the ruler: ...". The start and end of the range follow as a time from the start timecode. If **LOOP** is switched on, the box is already checked.
3.  Click **EXPORT**.

If no range is set, the box reads "Only a range (set a range in the ruler first)" and cannot be selected.

- A range delivers audio only. {{Video, MXF, edit list and AAF are then locked, because they describe the whole project.}{The video is then locked, because it needs the whole project.}}
- The finished mix is cut, that is exactly what you hear at this point, including a reverb tail that begins before the range. Nothing rings out beyond the end of the range.
- Loudness and normalization refer to the whole program, not to the excerpt. The message after the export points this out.
- The name of the mix and the voice stem contains the range, for example `_range-10h00m05s-10h00m35s`. So a partial delivery never looks like the complete one.
- **Every track individually** and the music report only take the range into account.

{{An export via Stream Deck or OSC always delivers the whole project, even if a range is set in the ruler.

}{}}{{### 12.8 For other programs: edit list, AAF and music report}{### 12.8 For other programs: music report and cart data}}

In the **FOR OTHER PROGRAMS** group you choose additions to the delivery.

| Check box                                      | Result                                                                             | Requirement                       |
|------------------------------------------------|------------------------------------------------------------------------------------|-----------------------------------|
{{| Edit list for other DAWs (AES31, .adl)         | Edit list for opening the project in another DAW                                   | Project saved, no range           |
| Music report (CSV and PDF)                     | List of all music cues as a table (CSV) and as a PDF                               | At least one music cue            |
}{| Music report (CSV)                             | List of all music cues as a table (CSV)                                            | At least one music cue            |
}}{{| Project for other DAWs with media (AAF, .aaf)  | AAF file with all tracks and regions plus a folder with copies of the audio files    | Project saved, no range           |
}{}}| Cart data for radio automation (in the WAV of the mix) | Cart data in the WAV file of the mix | **Audio mix** {{as WAV or MP2 (.wav)}{as WAV}} |

{{**Project with media (AAF):** The file `<Name>.aaf` is created, and next to it the folder `<Name>_AAF_Media` with copies of the audio files used. The AAF points to these copies, so the delivery folder is complete.

The AAF contains:

- every track with its regions: position, entry point into the source file and length;
- the region level including the clip gain line;
- fades and crossfades;
- start timecode and frame rate of the project.

Stereo tracks are written as two mono tracks (left and right). Fade shapes that AAF does not know go out as linear fades.

Not included in the AAF are faders, pan, automation, plugins and the built-in processing (sound modules). The mixing is done in the receiving program. Muted regions and regions with a sample rate different from the project are missing. The message after the export names what was left out or adjusted, for example "AAF written - 2 regions left out (muted, unsaved or at another sample rate)". If the project has not been saved yet, "Save the project first - the AAF points at its audio files." appears.

}{}}**Music report:** It lists every music cue in chronological order, for example for reporting to a collecting society. Every region on a track with the role Music counts. Muted or inactive tracks and muted regions are left out. Muting by automation, solo on other tracks and passages covered by other regions are not taken into account. In case of doubt the list may therefore contain one cue more than can be heard.

| Column                                                         | Content                                                                 |
|----------------------------------------------------------------|-------------------------------------------------------------------------|
| No.                                                            | Sequential number                                                       |
| Title, Artist, Composer, Publisher, Album, ISRC, Copyright     | Information from the music file. If the title is missing, the file name appears there |
| Source file                                                    | Name of the imported file                                               |
| Track                                                          | Name of the track                                                       |
| In, Out                                                        | Timecode from the start timecode of the project                         |
| Duration                                                       | Minutes:seconds                                                         |

The app reads the information from the file {{when importing an audio file and when importing an AAF,}{when importing an audio file,}} for example from the ID3 tags of an MP3 or the tags of an M4A, AIFF or WAV file. It stays with the region, even if the file was converted to a different format in the project. Later changes to the original file do not reach the project.

{{The files `<Name>_music_report.csv` and `<Name>_music_report.pdf` are created. The CSV file uses semicolons and opens in common spreadsheet programs with correct special characters. At the top, the PDF in A4 landscape names the number of music cues and their total duration, for example "Music cues: 4, total 3:12". }{The file `<Name>_music_report.csv` is created. It uses semicolons and opens in common spreadsheet programs with correct special characters. The Mac app writes a PDF version. }}The music report does not need a saved project. With a range ([Section 12.7](#k12-7)) it only contains the cues in the range, shortened to the range. If the project contains no music, no file is written, and the message after the export says so.

**Cart data for radio automation:** Many radio automation systems read title, ID and air dates directly from the WAV file (cart chunk according to AES46). Enter the details under **PROJECT...** \> RADIO AUTOMATION (CART) ([Section 15.3](#k15-3)). With the checkbox on, they are written into the file of the mix, not into the stems. Markers with a cart ID ([Section 4.5](#k4-5)) go along as timers, eight at most. The message after the export lists them.

### 12.9 Export queue

With the queue you set up several exports with different settings and have them carried out one after the other, for example {{a WAV mix, an MP3 mix and an MXF.}{a WAV mix and an AAC mix.}}

1.  In the export window, choose the settings for the first export and click **Add to queue**. The **Export queue** window opens, and the export window stays open.
2.  Change the settings for the next export and click **Add to queue** again.
3.  In the **Export queue** window, click **Start queue**.

You can open the window at any time via File \> **Export queue...**. Each job shows its name, outputs and destination folder as well as its state: waiting, running, done, done with notes, failed or canceled. **Remove** deletes the selected job, **Remove finished** all that are no longer waiting. At the end the app reports "Export queue finished: ... done, ... not done."

- The settings of the export window are saved: outputs and formats, name, destination, normalization, loudness range and a selected range. When the queue is processed, each job is calculated with the current state of the project. Each job delivers the same files as the same export via **EXPORT**.
- If **Destination** is set to "Ask at every export", a job uses the export folder used last. There is no prompt.
- If the destination folder of a job cannot be reached, the job is skipped with "failed: destination not reachable", and the others continue.

### 12.10 Exporting a region as a file

{{Right-clicking a region and choosing **Export region as file...** saves the audio of this region as a file of its own. You choose the file name and the folder in the following dialog. The suggestions are the name of the region and the export folder used last.}{Touch and hold a region and choose **Export region as file...**. The app saves the audio of this region as a file of its own. You choose the folder in the following dialog; the file has the same name as the region. This also works without a subscription.}}

- The audio that can be heard in the region is exported, that is within its boundaries in the timeline.
- Format: WAV 24-bit at the sample rate of the region. A mono region stays mono.
- Clip gain, fades and the processing of the track are not included. If you need the processed sound, export with **Every track individually** and a range ([Section 12.7](#k12-7)) or use Render in place ([Section 12.11](#k12-11)).
- The file carries a BWF time stamp with the position of the region in the timeline, from the start timecode of the project.

### 12.11 Render in place

Render in place renders a track {{including its channel strip and inserts into a new audio track.}{including its sound modules into a new audio track. The function is part of the subscription ([Section 1.4](#k1-4)).}} This saves processing power or captures a state of the sound. The function is only available in Manual mode.

1.  Right-click the track header and choose **Render in place...**.
2.  In the **Render in place** window, set:
    - **Name of the new track:** the default is the track name with the ending `.rnd`.
    - **Render:** **Channel strip and inserts** or **Track output with fader and pan**.
    - **Source track:** **Make inactive** (default), **Mute** or **Keep**.
3.  Click **Render**.

The new track is created directly below the source track. It has {{no role, no inserts and no sound modules}{no role and no sound modules}}, because the sound is already in the file. The process is a single undo step.

| Render                          | What is rendered                                 | New track                                                                                                          |
|---------------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Channel strip and inserts       | Signal before the fader                          | Takes over fader, pan, automation, sends, output, VCA and link of the source track and therefore sounds like it    |
| Track output with fader and pan | Output of the track with fader, pan and automation | Fader at 0 dB, pan in the center, no automation. Output and sends as on the source track                         |

If you have selected a time range on the track ([Section 6.3](#k6-3)), only this range is rendered. The window names it, and the **Source track** line is then called **Regions in the range on the source track**: only the regions in the range are made inactive or muted.

The track must be active and audible, so it must not be muted, and solo on other tracks must be off. If a mono track becomes stereo through its channel strip and its pan is not in the center, render the track output. The app points this out in that case.

### 12.12 Loudness lane

The loudness lane shows, as a lane of its own labeled "LOUDNESS" below the tracks and bus lanes, how loud the rendered mix is over time. You switch it on and off via View \> **Loudness lane**; it is shown by default. The setting is kept across a restart.

- What is measured is the mix that the export writes, not the running monitoring. Before the first **AUTO MIX** or export and after every change that makes the mix outdated, the lane is gray and shows "Run AUTO MIX or export to measure the mix".
- The blue line is the momentary loudness (400 ms), the white one the short-term loudness (3 s), measured every 100 ms according to EBU R128.
- On the left are the integrated loudness of the whole program and the target value of the loudness profile.
- The green line shows the target value, the green band the tolerance of 1 LU above and below. The red line lies 5 LU above the target. Passages where the short-term loudness lies above it have a red background.

{{## 13 Remote recording, virtual camera and cue

In remote recording, the voice artist is at another location and connected via a browser or conferencing service. For this, voyzSESSION PRO comes with its own virtual audio device and a virtual camera. The voice artist sees your picture, hears video and director, and speaks directly into your recording track.

### 13.1 One-time setup

1.  **Installing the audio driver:** Settings \> Audio/Video..., there click **Install** at the virtual audio device. Then restart the app. Two devices are created: voyzSESSION Send (output from the app) and voyzSESSION Return (input into the app). To remove it again, click **Remove** in the same place.
2.  **Installing the camera:** In the app menu, choose **Install virtual camera...**. The app must be in the Applications folder for this. macOS requires approval under System Settings \> General \> Login Items & Extensions \> Camera Extensions. A restart may be necessary. **Virtual camera status...** shows whether the camera is active. To remove it: **Remove virtual camera...** in the app menu.
3.  In the A/V settings, switch on **Virtual camera (video to browsers)**.


### 13.2 Running a session

1.  In the conferencing or browser service (for example SessionLink PRO, Zoom or Teams), set: microphone = voyzSESSION Send, speakers = voyzSESSION Return, camera = voyzSESSION.
2.  In voyzSESSION PRO, assign the voice track to the input voyzSESSION Return L (or R).
3.  In the mixer, on the **CUE** channel strip, measure the latency with **MEASURE**. The app sends a quiet test tone to the voice artist and looks for it in the return path. The result is shown in milliseconds.
4.  Record as usual ([Chapter 4](#k4)).
5.  **After recording:** Right-click the take \> **Align by remote latency**. The take is moved forward by the measured delay and is then in sync with the picture again.

### 13.3 Cue: what the voice artist hears

The cue path to the voice artist contains the sound of the video and playback tracks, the previous takes and the talkback. The artist's own live voice is not sent back, so that they do not hear themselves delayed.

- **TALK** in the **CUE** channel strip switches on the talkback microphone, only while stopped. Talkback is never heard on your own speakers.
- The cue fader controls the volume to the voice artist (-48 to +6 dB). Sending takes place at -23 LUFS.
- During normal playback, the return path is only audible if the I button (input monitoring) is active on the track. During recording it is always audible.

### 13.4 Booth window and video window

For a voice artist in your own booth there is the booth window (Window \> Booth window, Cmd+Shift+B). It is shown on a monitor connected via HDMI and is therefore free of delay. The prompter is on the left, the picture with timecode on the right; during recording a red frame appears. The video window (Window \> Video window, Cmd+9) shows only the video without a frame. Under Window \> Video on you choose where it appears (automatically, on an external display or as a window) and show the timecode. The picture or the booth view can also be sent to a video device ([Section 13.5](#k13-5)).

### 13.5 Sending the picture to a video device

voyzSESSION PRO can output the picture through a video device from Blackmagic Design, for example to a reference monitor or to the monitor in the voice booth. The output has been tested with the UltraStudio Express Monitor 3G. The sound continues to run through your interface.

**Setting up**

1.  Download "Desktop Video" version 16 or newer from the Blackmagic Design support page and install it. Check which macOS version the driver requires: it may be newer than the one voyzSESSION PRO needs.
2.  macOS then asks about new extensions. Open System Settings \> General \> Login Items & Extensions, choose the "By Category" tab under "Extensions" and switch on the Blackmagic entries. There are several, and the next one may only appear once the previous one is switched on.
3.  Connect the device with a Thunderbolt cable. A simple USB-C charging cable fits the socket but is not enough: the app will not find the device.

**Switching it on:** Open Settings \> Audio/Video... and, in the **VIDEO HARDWARE** section, choose under **CONTENT** what the device puts out. The same choice is in the menu under Window \> Video on \> Video hardware.

- **Picture only:** the video filling the screen, without overlays. During the pre-roll the streamer runs along if it is switched on ([Section 4.2](#k4-2)).
- **Picture and timecode:** the video large, with a strip showing the timecode below it. The timecode turns red during the pre-roll and while recording.
- **Booth (prompter, picture, timecode):** the view of the booth window, with the prompter on the left, the picture with timecode on the right and a red frame during recording.
- **FORMAT:** the format your monitor accepts. 1080p50 suits material with 25 and with 50 frames per second. For material with 23.976 or 24 frames, choose the format with the same frame rate, otherwise frames repeat unevenly.
- **PICTURE OFFSET:** Many monitors show the picture with a delay. Choose a value marked "earlier" until picture and sound match.

The settings apply to the Mac, not to the project, and are kept after a restart. If you unplug the device, the app keeps working; when you plug it back in, the picture returns.

**The entry is greyed out:** The reason is given next to it. Either the driver is missing, it is too old (Desktop Video 16 or newer is needed), or no device is connected. If the app reports "The video device is in use by another application.", stop the video output there.

}{}}{{## 14 External control: Stream Deck, control surfaces, OSC

voyzSESSION PRO can be controlled with an Elgato Stream Deck, a Mackie Control surface or via OSC. This is useful, for example, when a voice artist works alone in the booth.

### 14.1 Stream Deck

1.  In the app menu, choose **Stream Deck: install plugin...**. The Elgato software takes over the plugin.
2.  Under **Stream Deck: load layout**, choose the matching template: Stream Deck (15 keys), Stream Deck MK.2 (15 keys), Stream Deck Mini (6 keys), Stream Deck XL (32 keys) or Stream Deck + (dials).
3.  In the A/V settings, switch on **OSC remote control**. The plugin communicates with the app via OSC.

The keys show the state of the app, for example on/off or current values. The channel strip keys are in the same order as in the mixer and also switch playback tracks.

### 14.2 Mackie Control surface (MCU)

In the A/V settings, under **MCU FADER CONTROLLER (MIDI)**, select the MIDI port of your surface. The addition **RECEIVING** indicates that data is arriving from the surface.

| Control on the surface          | Function                                                |
|---------------------------------|---------------------------------------------------------|
| 8 faders (touch-sensitive)      | Volume of the strips, like the fader on screen          |
| V-Pot, press V-Pot              | Pan, pan to center                                      |
| REC, SOLO, MUTE, SELECT         | Per channel (REC on tracks, not on buses)                  |
| PLAY, STOP, RECORD              | Transport (STOP while stopped jumps to the start)       |
| CYCLE                           | Loop                                                    |
| Rewind, Fast forward            | Winding                                                 |
| BANK, CHANNEL                   | Shift the fader bank by 8 or 1 strip                    |

The fader bank contains first the tracks, then your groups and AUX buses, the VCA faders, the VOICE and IT groups if present, and finally the master. The timecode display of the surface runs along.

### 14.3 OSC and displays in the browser

- **OSC:** With **OSC remote control** the app receives on port 8000. By default it only accepts commands from programs on the same computer, for example from the Stream Deck. For a control surface or script on another computer, switch on **Accept OSC from other computers**. Then any device in the network can control the app, because OSC has no password. The switch takes effect immediately and can only be operated when OSC remote control is switched on. If OSC was already switched on before the update to version 2.1, reception from the network stays switched on.
- **Replies:** The app reports states back, by default to 127.0.0.1:9000 (changeable under **OSC REPLY TO**, for example `192.168.1.42:9000` for another computer).
- Via OSC you can reach transport, track functions (arm, solo, mute, automation mode, polarity), editing, markers, views, mono and dim of the monitoring, **AUTO MIX**, save, export and talkback. An export via OSC always delivers the whole project ([Section 12.7](#k12-7)). On an OSC console with a fader bank, the VCA faders come after the AUX buses, with fader, mute, solo and name.
- **Console displays in the browser:** Switch on **Console displays (web)**, copy the addresses with **COPY URLS** and open them on a tablet or second computer in the same network (port 8422, with an access key in the address). The connection is not encrypted: anyone who can read the network traffic sees the access key and can open the displays too. The project and the mix cannot be changed this way, only viewed; the touch tile can also scroll and zoom the timeline view.

}{}}## 15 Settings, projects, saving and recovery

### 15.1 Settings > General{{ (Cmd+,)}{}}

| Row                       | Function                                                                                                                                       |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Language                  | Automatic (system language), Deutsch, English, Français, Español, Italiano, Português. The change takes effect at the next start.             |
| Prompter reading language | Language in which speech recognition follows the text                                                                                         |
| Level Check               | "Show level check at startup" on or off. Off by default.                                                                                       |
| Transcription             | "Transcribe recordings automatically" on or off. {{Off by default: the app}{Needs the speech model. Off by default: the app}} then transcribes as soon as the Script Editor is shown or a function needs the text ([Section 5.2](#k5-2)). |
| Transcription language    | **Automatic (detect)** or a fixed language. Applies to recordings transcribed afterwards. |
| Hints                     | "Show hints again" shows one-time hints again                                                                                                  |
| Project backups           | How many earlier versions of the project file are kept: Off, 3, 5, 10, 20 or 50. Default 10 ([Section 15.4](#k15-4))                         |

Directly in the Settings menu is the **Crossfade on overlap** switch (switched on by default, see [Chapter 6](#k6)).

### 15.2 Settings > Audio/Video (A/V... button)

The window is divided into the groups {{**AUDIO DEVICE**, **VIDEO HARDWARE**, **ROUTING**, **MONITORING AND RECORDING** and **CONTROL**.}{**AUDIO DEVICE**, **ROUTING** and **MONITORING AND RECORDING**.}}

- **OUTPUT and INPUT:** {{output and input device, selectable independently of each other, for example a USB microphone together with an interface.}{iPadOS determines the device. A connected interface, USB microphone or pair of headphones is used automatically.}}
- **SAMPLE RATE and BUFFER SIZE:** buffer size from 32 to 1024 samples. A small buffer shortens the delay in the headphones, but increases the processing load. Below it is the measured total delay ("Round trip ... ms").
{{- **VIDEO HARDWARE:** picture output through a video device from Blackmagic Design, with **DEVICE**, **CONTENT**, **FORMAT** and **PICTURE OFFSET** ([Section 13.5](#k13-5)). If the driver is missing, only a note about it appears here.
}{}}- **Direct hardware monitoring (mute software monitor):** leave it switched on if you monitor yourself through the interface (default). Software monitoring is then silent, so that you do not hear yourself twice.
- **RECORDING DELAY:** shifts new takes by a few samples if the interface records them offset.
{{- **Low latency monitoring - on armed / monitored tracks:** shortens the delay when monitoring during recording. On armed and monitored tracks, plugins are bypassed as soon as their combined delay exceeds the **Limit** value (0 to 30 ms, default 5 ms). These plugins are marked orange. In addition, these tracks drop out of the latency compensation of the groups and AUX buses, so that their input can be heard without additional delay. The export is not affected. After every start the switch is off. The app remembers the **Limit** value.
- **Also:** MCU surface, virtual audio device, console displays in the browser, OSC and virtual camera ([Chapter 13](#k13) and 14).

}{- **Low latency monitoring - on armed / monitored tracks:** shortens the delay when monitoring during recording. Armed and monitored tracks then drop out of the latency compensation of the groups and AUX buses. The export is not affected. After every start the switch is off.

}}### 15.3 Project settings (PROJECT... button)

Changes take effect immediately.

- **AUDIO, sample rate:** The sample rate is determined by the project, not by the interface. For an empty project you set it directly. If the project already contains material, choose **Save copy at different sample rate**. The app then converts a copy; the original stays unchanged.
- **TIME AND PICTURE:** frame rate (23.976 to 60 fps, including drop frame), start timecode (quick selection 00:00:00:00 or 10:00:00:00) and **Take from video**. If the frame rate of the video differs, it is shown in red.
- **LOUDNESS:** loudness profile and mix style ([Section 7.1](#k7-1)).
- **EPISODE:** details for podcasts ([Section 12.5](#k12-5)).
- **RADIO AUTOMATION (CART):** Cut ID, category, classification, client ID, out cue, web address and air dates. Without a date, the item is valid immediately and does not expire. Title, author and comment come from the episode. The details are only written into the file if the **Cart data** checkbox is on in the export ([Section 12.8](#k12-8)).

### 15.4 Saving, templates, recovery

- {{Save with Cmd+S, Save as with Cmd+Shift+S or with the **FILE** button. A project is a folder with the extension `.voyz`.}{Save and Save as are in the **FILE** menu. A project has the extension `.voyz` and is stored in the app's `Projects` folder. In the Files app you find it under **On My iPad** \> **voyzSESSION**. Projects you put there appear under **FILE** \> **Open project...**.}} Projects from versions up to 2.2.0 end in `.satkproj`; the app still opens them and keeps their extension when saving. Those older versions cannot open `.voyz`. Recordings are stored directly in the `audio` subfolder of the saved project. A new project should therefore be saved before the first recording. The project also remembers the position of the playhead; the next time you open it, the playhead is back in the same place.
- **Project backups:** Each time you save, the app places the previously saved project file in the `Backups` subfolder of the project. This is only the project file, without audio. You set how many backups are kept under Settings \> **General...** (default 10). When that number is reached, the oldest backup is dropped.
- **Going back to an earlier version:** In the **FILE** button, **Revert to saved** opens the project as it was last saved. All changes since the last save are lost, and this cannot be undone. Under **Revert to backup** are the backups with date and time, the newest first. The chosen backup is opened, and the saved project stays unchanged until you save. After that it becomes a backup itself. Both commands ask for confirmation first and are only available for a saved project.
- {{Cmd+S during an **AUTO MIX**}{Saving during an **AUTO MIX**}} is queued and carried out afterwards.
- **Templates:** **FILE** \> **Save current as template...** saves tracks, settings,{{ inserts,}{}} profile and prompter text, but no recordings, no video, no chapters and no markers. Sound module values you set by hand are included, those of the EQ too. What the AUTO MIX calculated from the audio is left out, as are playback speed and shuffle. You then create new projects with **FILE** \> **New from template**. In the template, playback tracks keep their role and their assignment to the audio tracks of the video. At the next video import, the app fills these tracks ([Section 3.4](#k3-4)). The export destination is also saved in the template.{{}{ You remove one of your own templates with **FILE** \> **Delete template**.}}
- **Automatic backup:** When there are changes, the app saves a recovery state every 30 seconds. After a crash, it offers this state at the next start. **Restore** opens it, {{**Discard** moves it to the Trash. **Later** or Esc leaves it in place,}{**Discard** deletes it. **Later** leaves it in place,}} and the app asks again at the next start. If there are several states, one window lists them all with project name and time; the newest is selected.
- **Interrupted recording:** If a running recording was interrupted by a crash, the app reports "Interrupted recording found" the next time it opens. **Restore** creates a take from it, {{**Discard** moves the files to the Trash. **Later**, Esc or closing the window leave it unchanged,}{**Discard** removes the files. **Later** or closing the window leaves them unchanged,}} and the app asks again the next time it opens.
{{- **Quitting:** If there are unsaved changes, the app asks whether to save, discard or cancel. The same question appears with New and Open.}{- **Leaving the app:** When you switch to another app, voyzSESSION PRO saves the current state by itself. Even if iPadOS has quit the app in the meantime, it opens the same project at the next start, including unsaved changes. Recording and playback continue in the background. With New and Open, the app asks whether to save or discard unsaved changes.}}
- **Sessions:** {{The field with the project name in the header bar}{The list icon in the header bar}} opens the list of your sessions. Every project you open is added by itself, up to 100 projects. Clicking another project saves the open one and switches{{; Ctrl+Tab and Ctrl+Shift+Tab go to the next and previous session.}{.}} Next to each project you see whether it has been exported, changed since the export or not exported yet. **Add project to Sessions...** adds a project, **Remove from Sessions** only takes it off the list; the files stay.

{{}{### 15.9 Handing over to the Mac

You can continue working on a project from the iPad in voyzSESSION PRO on the Mac, with all tracks, edits and settings. The handover needs no subscription on the iPad.

1.  Choose **FILE** \> **Hand over to the Mac...**. The app saves the project and opens the share sheet.
2.  Choose how to send it, for example AirDrop or **Save to Files** (iCloud Drive, USB stick).
3.  Open the project on the Mac in voyzSESSION PRO.

If the project contains a video, it is sent along as a second file. Keep the project and the video in the same folder on the Mac, so that the app finds the video. The project on the iPad stays as it is.

A current version of voyzSESSION PRO must be installed on the Mac.

}}### 15.5 Settings > Key commands (Alt+K)

Under Settings \> **Key commands...** you assign the keys of the app as you wish. The **Key commands** window lists the commands sorted by area, for example Transport, Edit, File and View. Next to each command are its keys.

- **Adding a key:** click the plus sign next to the command and press the desired key or key combination.
- **Changing or removing a key:** click the key and choose **Change this key-mapping** or **Remove this key-mapping**.
- **Conflicts:** If the key is already assigned to another command, the app asks whether it should be assigned to the new command instead (**Re-assign**).
- **Reset to defaults** resets all keys to the default assignment after a confirmation ([Appendix A](#anhang-a)).

The assignment is saved immediately and applies to all projects. A key that you take away from a command no longer triggers that command.

## Appendix

### A Keyboard shortcuts

{{The table shows the default assignment.}{The shortcuts apply when a keyboard is connected. The table shows the default assignment.}} Under Settings \> **Key commands...** (Alt+K) you can change the keys ([Section 15.5](#k15-5)). Keys without Cmd, Alt or Control have no effect while a text field is active.

| Area       | Key                               | Function                                                     |
|------------|-----------------------------------|--------------------------------------------------------------|
| Transport  | Space bar                         | Play, stop                                                   |
| Transport  | Alt+Space | Preview cut ([Section 6.15](#k6-15)) |
| Transport  | R                                 | Start or stop recording                                      |
| Transport  | L                                 | Loop on or off                                               |
| Transport  | Return, End, Home                 | To the start, to the end, to position 0                      |
| Transport  | Comma, period                     | 1 second back or forward                                     |
| Markers    | Alt+M                             | Set a marker                                                 |
| Markers | Cmd+Shift+Return | Set a chapter at the playhead |
| Markers    | 1 to 9, Shift+1 to 9              | Set a marker, jump to a marker                               |
| Markers    | Alt+comma, Alt+period             | Previous or next marker                                      |
| Edit       | Cmd+Z, Cmd+Shift+Z                | Undo, Redo                                                   |
| Edit       | Cmd+E                             | Split                                                        |
| Edit       | Cmd+G, Cmd+Shift+G | Group regions, ungroup regions |
| Edit       | Cmd+X                             | Cut                                                          |
| Edit       | Cmd+C, Cmd+V, Cmd+D               | Copy, Paste, Duplicate                                       |
| Edit       | Cmd+A                             | Select all takes                                             |
| Edit       | Delete or Backspace               | Delete the selection (time range, takes or selected tracks)  |
| Edit       | M                                 | Mute region                                                  |
| Edit       | S                                 | AutoCut                                                      |
| Edit | Q, W | Trim start to playhead, Trim end to playhead |
| Edit | Cmd+Alt+1 to 9 | Store selection in bin 1 to 9 ([section 6.11](#k6-11)) |
| Edit       | F                                 | Fade or crossfade                                            |
| Edit       | I                                 | Import audio at the playhead                        |
| Edit       | Cmd+Up/Down Arrow                 | Move the take to the neighboring track, with Shift copy it   |
| Edit       | Left/Right Arrow                  | Move the selection by 1 frame, with Shift by 1 second        |
| View       | Cmd+=, Cmd+Minus                  | Zoom                                                         |
| View       | 0, Z                              | Whole project, selection                                     |
| View       | Control+Alt+Up/Down Arrow         | Track height                                                 |
| View       | Cmd+1, Cmd+2, Cmd+3               | Video, prompter, Script Editor on/off                        |
| View       | Cmd+Alt+Up/Down Arrow             | Height of the waveform                                       |
| Mix        | Cmd+M                             | AUTO MIX                                                     |
| Project | Cmd+N, Cmd+O | New empty project, open project |
| Project    | Cmd+S, Cmd+Shift+S                | Save, Save as                                                |
| Window     | Cmd+,                             | Settings \> General                                          |
| Window     | Alt+K                             | Settings \> Key commands                                     |
{{| Window     | Cmd+9                             | Video window                                               |
| Window     | Cmd+Shift+B                       | Booth window                                                 |
}{}}| Window     | Cmd+Shift+K                       | Chapters                                                     |
| Prompter   | Cmd+Plus, Cmd+Minus, Cmd+0        | Font size                                                    |
| Help       | Cmd+Shift+/                       | User Guide                                                   |

### B Glossary

| Term                            | Meaning                                                                              |
|---------------------------------|--------------------------------------------------------------------------------------|
| AUTO MIX                        | Automatic mix in Assist mode                                                         |
| AUX bus                         | Collective channel fed via sends, for example for a shared reverb                    |
| Bounce                          | Writing the mix to a file exactly as it sounds                                       |
| Clip gain                       | Volume directly on the take, before the channel strip                                |
| Crossfade                       | Transition between two takes                                                         |
| Ducking                         | Automatic lowering of music or atmosphere while someone is speaking                  |
| Fader                           | Slider for the volume                                                                |
| Group                           | Collective channel that tracks feed via their output, for example VOICE and IT       |
{{| Insert                          | Slot for a plugin in the channel strip                                               |
}{}}| IT (international sound mix)    | All components except the voice: production sound, music, atmosphere, effects        |
| Link                            | Connection of tracks whose fader, mute, solo and record enable react together        |
| LRA                             | Loudness range, that is, how much the loudness varies over the program               |
| LUFS, LU                        | Units for perceived loudness. -23 LUFS is the television standard in Europe.         |
| Production sound (O-Ton)        | Original sound from the video, for example an interview                              |
| Polarity                        | Orientation of the waveform. Inverted, it cancels out with the original              |
| Pre-fader, post-fader           | Tap of a send before or after the fader                                              |
| Pre-roll, post-roll             | Lead-in and run-out of a recording                                                   |
| Punch                           | Recording only in a defined range to replace a passage                               |
| Reconform                       | Adapting the project to a changed picture edit                                       |
| Role                            | Type of content of a track (voice, music and so on), controls the automatic mix      |
| Arm                             | Prepare a track for recording                                                        |
| Send                            | Branch of a signal to an AUX bus, in addition to the output                          |
| Sidechain                       | External signal that {{a plugin or EQ band reacts}{an EQ band reacts}} to                                   |
| Stem                            | Single component of the mix as a separate file, for example only the voice           |
| Sync point                      | Marked place in a take that determines its position when moving and spotting         |
| Take, region                    | Recorded or imported piece of audio on a track                                       |
| Region group | Regions that are selected and edited together{{ (Cmd+G)}{}} |
| True peak (dBTP)                | Actual highest peak value of the signal                                              |
| VCA                             | Fader without audio of its own that changes the volume of its members together       |

### C Troubleshooting

| Problem                                                 | Solution                                                                                                                                                                       |
|---------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Level Check shows "No signal"                           | {{Check the microphone in the Level Check and under A/V... \> INPUT. Also check whether macOS allows microphone access (System Settings \>}{Check the connection of the microphone and the input in the track header. Also check whether iPadOS allows microphone access (Settings \>}} Privacy & Security \> Microphone).    |
| REC does not start a recording                          | A track must be armed (R). Without an armed track, the app reports "No track armed". A new project must be saved first.                                                       |
| You hear your own voice doubled or reverberant          | The voice comes through the interface and the software at the same time. Switch on Direct hardware monitoring (mute software monitor) under A/V... or switch off the direct monitor on the interface. |
| AUTO MIX does not start                                 | Switch off Solo, end any running recording, switch to Assist mode. At least one take must exist.                                                                              |
| AUTO MIX lights up blue                                 | The saved mix no longer matches the project. Run AUTO MIX again.                                                                                                               |
| Message that the export would clip (Manual mode)        | Pull down the master fader or enable "Normalize" when exporting.                                                                                                               |
{{| A plugin is missing from the list                       | Choose Rescan plugins... in the slot menu. Instruments are never offered.                                                                                                      |
| A plugin makes the app crash                            | The plugin goes on the block list at the next start. After an update of the plugin, rescan.                                                                                    |
}{}}| The prompter does not follow the voice                  | {{Allow speech recognition in macOS and switch on dictation.}{Allow speech recognition (Settings \> Privacy & Security \> Speech Recognition) and switch on dictation.}} Set the language of the text with LANG.                                                                             |
| The Script Editor stays empty                           | Check the role of the track: only voice and production sound tracks get text. An imported file often has "No role"; in that case, choose **Production sound**. After that, press Transcribe if the button appears ([Section 5.2](#k5-2)).                                                                                                                          |
{{| The virtual camera does not appear                      | The app must be in the Applications folder. Approve the extension in System Settings, restart the Mac if necessary and switch on the camera under A/V...                     |
| voyzSESSION Send or Return is missing                   | Install the driver under A/V... and restart the app.                                                                                                                           |
| Video hardware is greyed out or shows no picture | The reason is given there: install or update Desktop Video (version 16 or newer), switch on its extensions in System Settings, connect the device with a Thunderbolt cable. If another application is using the device, stop the video output there ([Section 13.5](#k13-5)). |
}{| The speech model cannot be loaded | Check the internet connection. About 720 MB must be free on the iPad. Then tap Transcribe again. |
| A subscription is not recognized | Open Settings \> Subscription... and tap Restore purchases. The iPad must be signed in with the Apple Account that bought the subscription. |
}}| The frame rate is shown in red                          | Video and project have different frame rates. Under PROJECT..., choose "Take from video".                                                                                      |
| Export stops: destination not reachable                 | {{Connect the server drive or choose another folder under Destination in the export window.}{In the export window, choose the folder again under Destination or set "Ask at every export".}} |
{{| AAF import: media files not found                       | Click **Choose folder...** and select the folder with the media of the edit. The app also searches subfolders. |
}{}}| A take cannot be moved | Its position is locked (lock before the name). {{Right-click and switch}{Touch and hold the take and switch}} off Lock position. |
| Insert time or Delete and move does nothing | First drag a time range across the tracks. If the app reports locked regions, unlock them. |
| Paste does not insert everything | There are not enough tracks below the target track for multitrack content. Create tracks or paste further up. |
| Move to original time stamp is missing or grayed out | The file has no BWF time stamp, or the time stamp lies before the start timecode of the project. Check the start timecode with the PROJECT... button. |
| Reconform: times do not fit the start timecode | Adjust the start timecode and frame rate under PROJECT... to the sequence and run Reconform again. |
| A track has disappeared after opening | It is hidden. A blue line below the track before it shows the place. Right-click a track header, Show all tracks. |
| A track is silent after deleting a group | Its output is set to No Output. In the channel strip, choose a new destination under OUTPUT or undo the deletion {{with Cmd+Z}{with Undo}}. |
| The app has crashed                                     | At the next start, choose recovery. The app backs up every 30 seconds when there are changes.                                                                                  |
{{| Support asks for the log | In the app menu voyzSESSION PRO, choose Show log in Finder. The Finder highlights the file `voyzSESSION.log`. |
}{}}| Several regions move together | They are grouped (chain links before the name). {{Press Cmd+Shift+G to ungroup them.}{Separate them with Edit \> Ungroup regions.}} |
| Wrong interface language                                | Choose Settings \> General \> Language and restart the app.                                                                                                                    |

### D Trademarks

All product and company names mentioned in this manual are trademarks or registered trademarks of their respective owners. They are mentioned only to indicate what voyzSESSION PRO works with. Their mention does not imply any affiliation with or endorsement by these companies.
