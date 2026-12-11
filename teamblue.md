# Skin catalog - teamblue

Source: branch `8.0`, commit of 2026-11-11

| Item | Count |
|---|---|
| skin.py attributes | 62 |
| XML tags read by skin.py | 32 |
| Renderer | 30 |
| Converter | 51 |
| Sources | 21 |
| Screens (core) | 190 |
| Screens (plugins) | 122 |
| Screens with a default skin | 234 |
| Screens in data/ XML files (TV) | 220 |
| Screens in data/ XML files (display/LCD) | 58 |

## skin.py attributes

`alphatest`, `animationPaused`, `backgroundColor`, `backgroundColorSelected`, `backgroundCrypted`, `backgroundEncrypted`, `backgroundNotCrypted`, `backgroundPixmap`, `borderColor`, `borderWidth`, `colposition`, `conditional`, `cornerRadius`, `dividechar`, `enableWrapAround`, `flags`, `font`, `foregroundColor`, `foregroundColorSelected`, `foregroundCrypted`, `foregroundEncrypted`, `foregroundNotCrypted`, `halign`, `itemCornerRadius`, `itemCornerRadiusSelected`, `itemHeight`, `itemWidth`, `noWrap`, `objectTypes`, `orientation`, `pixmap`, `pointer`, `position`, `resolution`, `scale`, `scaleFlags`, `scrollbarBackgroundPicture`, `scrollbarbackgroundPixmap`, `scrollbarMode`, `scrollbarSliderBorderColor`, `scrollbarSliderBorderWidth`, `scrollbarSliderForegroundColor`, `scrollbarSliderPicture`, `scrollbarWidth`, `secondfont`, `seek_pointer`, `selectionDisabled`, `selectionPixmap`, `selectionPixmapLarge`, `shadowColor`, `shadowOffset`, `size`, `sliderPixmap`, `split`, `text`, `textOffset`, `title`, `transparent`, `valign`, `widgetBorderColor`, `widgetBorderWidth`, `zPosition`

## Accepted values per attribute

| Attribute | Values |
|---|---|
| `alphatest` | blend, off, on |
| `applyAll` | pixmap, scale |
| `cornerRadius` | bottom, bottomLeft, bottomRight, left, right, top, topLeft, topRight |
| `enableWrapAround` | enabled, on, true, yes |
| `halign` | block, center, left, right |
| `itemCornerRadius` | bottom, bottomLeft, bottomRight, left, right, top, topLeft, topRight |
| `itemCornerRadiusSelected` | bottom, bottomLeft, bottomRight, left, right, top, topLeft, topRight |
| `noWrap` | enabled, on, true, yes |
| `orientation` | orBottomToTop, orHorizontal, orLeftToRight, orRightToLeft, orTopToBottom, orVertical |
| `scale` | enabled, on, true, yes |
| `scaleFlags` | moveCenter, moveCenterBottom, moveCenterTop, moveLeftBottom, moveLeftCenter, moveLeftTop, moveRightBottom, moveRightCenter, moveRightTop, none, scale, scaleCenter, scaleCenterBottom, scaleCenterTop, scaleKeepAspect, scaleLeftBottom, scaleLeftCenter, scaleLeftTop, scaleRightBottom, scaleRightCenter, scaleRightTop |
| `scrollbarMode` | showAlways, showLeft, showNever, showOnDemand |
| `selectionDisabled` | enabled, on, true, yes |
| `transparent` | enabled, on, true, yes |
| `valign` | bottom, center, top |

Legacy aliases (old name -> current name): 

Accepted coordinate tokens: `e` `center` `c` `w` `h` `%` `f` `*`

## Skin parameters read by the code (70)

| Parameter | Used in |
|---|---|
| `AboutHddSplit` | image:Screens/About.py |
| `AutoscaleSVG` | image:Tools/LoadPixmap.py |
| `AutotimerListChannels` | image:skin.py |
| `AutotimerListDays` | image:skin.py |
| `AutotimerListHasTimespan` | image:skin.py |
| `AutotimerListIcon` | image:skin.py |
| `AutotimerListRectypeicon` | image:skin.py |
| `AutotimerListTimerName` | image:skin.py |
| `AutotimerListTimespan` | image:skin.py |
| `ChoicelistDash` | image:Components/ChoiceList.py |
| `ChoicelistName` | image:Components/ChoiceList.py |
| `ChoicelistNameSingle` | image:Components/ChoiceList.py |
| `ChoicelistSeparatorColor` | image:Components/ChoiceList.py |
| `ChoicelistUseGraphicalSeparator` | image:Components/ChoiceList.py |
| `CiModuleControlColors` | image:Components/Renderer/CiModuleControl.py |
| `ConfigListSeperator` | image:Components/ConfigList.py, image:Plugins/SystemPlugins/VideoEnhancement/plugin.py |
| `ConfigListSlider` | image:Components/ConfigList.py |
| `DreamexplorerIcon` | image:skin.py |
| `DreamexplorerName` | image:skin.py |
| `ExpandableListCategory` | image:skin.py |
| `ExpandableListIcon` | image:skin.py |
| `ExpandableListItem` | image:skin.py |
| `ExpandableListLock` | image:skin.py |
| `FileListIcon` | image:Components/FileList.py, image:Plugins/Extensions/FileCommander/FileList.py |
| `FileListMultiIcon` | image:Components/FileList.py, image:Plugins/Extensions/FileCommander/FileList.py |
| `FileListMultiLock` | image:Components/FileList.py, image:Plugins/Extensions/FileCommander/FileList.py |
| `FileListMultiName` | image:Components/FileList.py, image:Plugins/Extensions/FileCommander/FileList.py, image:Plugins/Extensions/FileCommander/addons/unarchiver.py |
| `FileListName` | image:Components/FileList.py, image:Plugins/Extensions/FileCommander/FileList.py, image:Plugins/Extensions/FileCommander/addons/unarchiver.py |
| `FrontendInfoColors` | image:Components/Addons/ServiceInfoBar.py, image:Components/Converter/FrontendInfo.py |
| `HddStateColors` | image:Components/Converter/HddState.py |
| `MenuIconSize` | image:Screens/Menu.py |
| `PartnerBoxBouquetListName` | image:skin.py |
| `PartnerBoxChannelListName` | image:skin.py |
| `PartnerBoxChannelListTime` | image:skin.py |
| `PartnerBoxChannelListTitle` | image:skin.py |
| `PartnerBoxE1TimerState` | image:skin.py |
| `PartnerBoxE1TimerTime` | image:skin.py |
| `PartnerBoxE2TimerIcon` | image:skin.py |
| `PartnerBoxE2TimerIconRepeat` | image:skin.py |
| `PartnerBoxE2TimerState` | image:skin.py |
| `PartnerBoxE2TimerTime` | image:skin.py |
| `PartnerBoxEntryListIP` | image:skin.py |
| `PartnerBoxEntryListName` | image:skin.py |
| `PartnerBoxEntryListPort` | image:skin.py |
| `PartnerBoxEntryListType` | image:skin.py |
| `PartnerBoxTimerName` | image:skin.py |
| `PartnerBoxTimerServicename` | image:skin.py |
| `PicturePlayerThumb` | image:Plugins/Extensions/PicturePlayer/ui.py |
| `PipHidePosition` | image:Screens/PictureInPicture.py |
| `PlayListIcon` | image:Components/MediaPlayer.py |
| `PlayListName` | image:Components/MediaPlayer.py |
| `PliExtraInfoColors` | image:Components/Converter/PliExtraInfo.py |
| `PluginBrowserDescr` | image:Components/PluginList.py |
| `PluginBrowserDownloadDescr` | image:Components/PluginList.py |
| `PluginBrowserDownloadIcon` | image:Components/PluginList.py |
| `PluginBrowserDownloadName` | image:Components/PluginList.py |
| `PluginBrowserIcon` | image:Components/PluginList.py |
| `PluginBrowserName` | image:Components/PluginList.py |
| `PositionerOnidTsidcolors` | image:Plugins/SystemPlugins/PositionerSetup/ui.py |
| `SelectionListDescr` | image:Components/SelectionList.py |
| `SelectionListLock` | image:Components/SelectionList.py |
| `ServiceInfoAltColor` | image:Screens/ServiceInfo.py |
| `ServiceInfoLeft` | image:Screens/ServiceInfo.py |
| `ServiceInfoRight` | image:Screens/ServiceInfo.py |
| `SetupIndent` | image:Screens/Satconfig.py |
| `SHOUTcastListItem` | image:skin.py |
| `VirtualKeyBoard` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardAlignment` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardPadding` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardShiftColors` | image:Screens/VirtualKeyBoard.py |

## Font aliases read by the code (22)

`Body`, `ChoiceList`, `Dreamexplorer`, `ExpandableList`, `FileList`, `FileListMulti`, `ImsSelectionList`, `PartnerBoxBouquetList0`, `PartnerBoxBouquetList1`, `PartnerBoxChannelEPGList0`, `PartnerBoxChannelList0`, `PartnerBoxChannelList1`, `PartnerBoxE2TimerMenu0`, `PartnerBoxE2TimerMenu1`, `PartnerBoxEntryList0`, `PartnerBoxEntryList1`, `PlayList`, `PluginBrowser0`, `PluginBrowser1`, `SelectionList`, `ServiceInfo`, `VirtualKeyBoard`

## Colors

- Built-in names: key_back, key_blue, key_green, key_red, key_text, key_yellow
- Window style colors: Background, LabelForeground, ListboxBackground, ListboxForeground, ListboxMarkedAndSelectedBackground, ListboxMarkedAndSelectedForeground, ListboxMarkedBackground, ListboxMarkedForeground, ListboxSelectedBackground, ListboxSelectedBorder, ListboxSelectedForeground, WindowTitleBackground, WindowTitleForeground
- Converted window style names: {}
- Named gradients in <colors>: no
- User overlay: skin_user_%s.xml
- Native color schemes: no
- Color parameters: ChoicelistSeparatorColor, CiModuleControlColors, FrontendInfoColors, HddStateColors, PliExtraInfoColors, PositionerOnidTsidcolors, ServiceInfoAltColor, VirtualKeyBoardShiftColors
- Screens with color buttons: 178, widget types: {'StaticText': 390, 'Label': 145, 'Button': 60, 'Boolean': 8}

## Attributes read by Python widgets (203)

`actionButtonsPos`, `alignment`, `allVisible`, `autoresizeMode`, `backgroundColor`, `backgroundColorMarked`, `backgroundColorMarkedSelected`, `backgroundColors`, `backupColor`, `backupColorSel`, `baseResolution`, `borderColor`, `borderWidth`, `bubbletextBackgroundColor`, `bubbletextFont`, `bubbletextPadding`, `buttonCornerRadius`, `colorEventProgressbar`, `colorEventProgressbarBorder`, `colorEventProgressbarBorderSelected`, `colorEventProgressbarSelected`, `colorFallbackItem`, `colors`, `colorServiceDescription`, `colorServiceDescriptionFallback`, `colorServiceDescriptionSelected`, `colorServiceDescriptionSelectedFallback`, `colorServiceNextDescriptionFallback`, `colorServiceRecorded`, `colorServiceRemainingDescriptionFallback`, `colorServiceSelectedFallback`, `columnsCompactDescription`, `columnsOriginal`, `compactColumn`, `currentPageStyle`, `dirShift`, `elements`, `EntryBackgroundColor`, `EntryBackgroundColorNow`, `EntryBackgroundColorSelected`, `EntryBorderColor`, `EntryFont`, `EntryForegroundColor`, `EntryForegroundColorNow`, `EntryForegroundColorSelected`, `EntryForegroundColorSelectedRec`, `EventBorderHorWidth`, `EventBorderVerWidth`, `EventBorderWidth`, `EventNamePadding`, `extendDirection`, `fieldMargins`, `font`, `fontName`, `fontSizesCompact`, `fontSizesMinimal`, `fontSizesOriginal`, `foregroundColor`, `foregroundColorEvent`, `foregroundColorEventborder`, `foregroundColorEventborderSelected`, `foregroundColorEventNextSelected`, `foregroundColorEventRemaining`, `foregroundColorEventRemainingSelected`, `foregroundColorEventSelected`, `foregroundColorMarked`, `foregroundColorMarkedSelected`, `foregroundColorNextEvent`, `foregroundColors`, `foregroundColorSelected`, `foregroundColorServiceNotAvail`, `halign`, `hColor`, `hidePip`, `iconMargin`, `iconSize`, `iconsWidth`, `IconXPadding`, `IconYPadding`, `isFrontDisplayPicon`, `itemHeight`, `itemHeights`, `itemHeightTwoLine`, `itemsDistances`, `itemWidth`, `labelColor`, `layoutStyle`, `linewidth`, `markerLine`, `markerLineColor`, `markerTextAlignment`, `maxPages`, `maxWidth`, `mColor`, `minWidth`, `noLabel`, `nonplayableMargins`, `noWrap`, `NumberOfItems`, `numOfSpaces`, `offset`, `options`, `orientation`, `partIconeShiftCompact`, `partIconeShiftMinimal`, `partIconeShiftOriginal`, `path`, `pathFont`, `pathForegroundColor`, `pbarHeight`, `pbarLargeWidth`, `pbarShift`, `permanent`, `picD`, `picL`, `picPage`, `picPageCurrent`, `picR`, `picServiceEventProgressbar`, `picU`, `pixmap`, `pixmaps`, `pixmapsDisabled`, `progressbarBorderWidth`, `progressbarHeight`, `progressBarWidth`, `progressPercentWidth`, `RecIconSize`, `renderType`, `resolution`, `rowsincolumn`, `rowSplit`, `satPosLeft`, `sColor`, `scrollbarBackgroundPicture`, `scrollbarbackgroundPixmap`, `scrollbarMode`, `scrollbarSliderPicture`, `selectionFrame`, `selectionListDescr`, `separatorLineColor`, `separatorLineSize`, `separatorLineThickness`, `sepLineColor`, `sepLineThickness`, `ServiceBackgroundColor`, `ServiceBackgroundColorDisabled`, `ServiceBackgroundColorRecording`, `ServiceBackgroundColorSelected`, `ServiceBorderColor`, `ServiceBorderHorWidth`, `ServiceBorderVerWidth`, `ServiceBorderWidth`, `ServiceFont`, `ServiceForegroundColor`, `ServiceForegroundColorDisabled`, `ServiceForegroundColorRecording`, `ServiceForegroundColorSelected`, `serviceInfoFont`, `serviceItemHeight`, `serviceNameFont`, `ServiceNamePadding`, `serviceNumberFont`, `serviceRemainingInfoFont`, `setColGap`, `setColWidths`, `setEventItemFont`, `setEventNameFont`, `setEventTimeFont`, `setFont`, `setIconDistance`, `setIconShift`, `setServiceNameFont`, `setTimeWidth`, `shadowColor`, `shadowOffset`, `showIcons`, `sidesMargin`, `size`, `sliderPixmap`, `small`, `spaceIconeText`, `spaceLeft`, `spaceRight`, `spacing`, `spacingAction`, `spacingActionColorGroups`, `spacingColor`, `spacingPixmapText`, `textBackColor`, `textColors`, `textSeparator`, `timeColor`, `titleFont`, `titleForegroundColor`, `titleSingleFont`, `transparent`, `trashShift`, `treeDescription`, `usePicLoad`, `valign`, `warningWrongSkinParameter`, `zPosition`

## Renderer

| Renderer | GUI widget | Own attributes |
|---|---|---|
| AudioIcon | ePixmap | path, size |
| Canvas | eCanvas |  |
| ChannelNumber | eLabel |  |
| CiModuleControl | eLabel | allVisible |
| Cover | ePixmap |  |
| FixedLabel | eLabel |  |
| FrontpanelLed |  |  |
| GaugeRender | eGauge |  |
| Label | eLabel |  |
| Listbox | eListbox | selectionFrame |
| NextEpgInfo | eLabel | foregroundColor, labelColor, noLabel, NumberOfItems, numOfSpaces, timeColor |
| NextEvents | eLabel |  |
| OMMetrixWeatherWidget | ePixmap |  |
| OMNextEvent | eLabel |  |
| OMaClockLcd | eCanvas | hColor, linewidth, mColor, sColor |
| Picon | ePixmap | isFrontDisplayPicon, path, size, usePicLoad |
| PiconLCD | ePixmap | path, size |
| PiconX | ePixmap | path |
| Pig | eVideoWidget | hidePip |
| Pixmap | ePixmap |  |
| PositionGauge | ePositionGauge |  |
| Progress | eSlider |  |
| RatingIcon | ePixmap | small |
| RatingIconLabel | eLabel | colors, extendDirection, sidesMargin |
| Renderer |  |  |
| RunningText | eWidget | backgroundColor, borderColor, borderWidth, font, foregroundColor, halign, noWrap, options, shadowColor, shadowOffset, transparent, valign |
| VideoSize | eLabel |  |
| Volume2Text | eLabel |  |
| VolumeText | eLabel |  |
| pstrRndr | ePixmap | path |

## Converter

| Converter | Recognized arguments |
|---|---|
| AnalogClock | Hours, Minutes, Seconds |
| ChannelNumbers | Australia, DVB-T, Europe |
| ClientsStreaming | ALL, ENCODER, INFO, INFO_RESOLVE, INFO_RESOLVE_SHORT, NAME, NUMBER, REF, SHORT_ALL |
| ClockToText | AsLength, AsLengthHours, AsLengthSeconds, Date, Format, Full, FullDate, InMinutes, LongDate, NoSpace, Proportional, ShortDate, Timestamp, VFD, WithSeconds |
| Combine |  |
| ConditionalShowHide | Blink, Invert |
| ConfigEntryTest | config. |
| Converter |  |
| CryptoInfo | FullInfo, VerboseInfo |
| EventName | Description, DURATION, ENDTIME, ExtendedDescription, FullDescription, Genre, IsRunningStatus, NAME, NameNext, NameNow, Pdc, PdcTime, PdcTimeShort, Rating, RatingTextAndColor, RawRating, SmallRating, STARTTIME, TIMERANGE |
| EventTime | Duration, EndTime, Progress, Remaining, StartTime |
| ExtendedServiceInfo | Config, OrbitalPosition, Provider, SatName, ServiceName, ServiceNumber, tuner_type |
| FrontendInfo | AGC, ATSC, BER, DVB-C, DVB-S, DVB-T, NUMBER, SNR, SNRdB, TYPE, USE_TUNERS_STRING |
| HddState | allvisible, external, internalall, internalhdd, internalssd, nolettername |
| MenuEntryCompare |  |
| MovieInfo | DURATION, FILESIZE, FileSize, FullDescription, MetaDescription, Name, RecordServiceName, RECSERVICE, ShortDescription, TIMECREATED |
| OMMetrixWeather | currentLocation, currentWeatherCode, currentWeatherTemp, currentWeatherText, forecastTodayCode, forecastTodayTempMax, forecastTodayTempMin, forecastTodayText, forecastTomorrowCode, forecastTomorrowTempMax, forecastTomorrowTempMin, forecastTomorrowText, title |
| OMaclock | Hours, Minutes, Seconds |
| PaxCaidDisplay | caid, msec |
| PaxRefString | CurrentRef, ServicelistRef |
| PliExtraInfo | All, CryptoBar, CryptoInfo, CryptoSpecial, CurrentCrypto, DVB-T, Gamma, OrbitalPosition, OrbitalPositionOrTunerSystem, PIDInfo, Resolution, ResolutionString, ServiceInfo, TerrestrialChannelNumber, TransponderFEC, TransponderFrequency, TransponderInfo, TransponderInfoMisPls, TransponderModulation, TransponderPolarization, TransponderSymbolRate, TunerSystem, TunerType, VideoCodec |
| Poll |  |
| ProgressToText | InPercent |
| RdsInfo | RadioText, RasInteractiveAvailable, RtpText |
| RemainingToText | InSeconds, NoSeconds, OnlyMinutes, Progress, WithSeconds, WithSecondsProgress |
| RotorPosition |  |
| STBInfo | DriverInfo, Full, HddInfo, HddTemp, LoadAvg, MemFree, MemTotal, Short, SwapFree, SwapTotal, SystemTemp, UsbInfo |
| SensorToText |  |
| ServiceInfo | AudioPid, AudioTracksAvailable, Editmode, Framerate, HasHBBTV, HasTelext, Is1080, Is4K, Is720, IsCrypted, IsHD, IsHDR, IsHDR10, IsHLG, IsMultichannel, IsNotWidescreen, IsSD, IsSDAndNotWidescreen, IsSDAndWidescreen, IsSDR, IsSoftCSA, IsStereo, IsStream, IsVideoAVC, IsVideoHEVC, IsVideoMPEG2, IsWidescreen, OnId, PcrPid, PmtPid, Sid, SubservicesAvailable, SubtitlesAvailable, TransferBPS, TsId, TxtPid, VideoHeight, VideoPid, VideoWidth |
| ServiceName | EditReference, NAME, NUMBER, Number, ORBPOS, Provider, PROVIDER, Reference, StreamUrl, TUNERSYSTEM |
| ServiceName2 | AllRef, Bouquet, cdnet, DVB-C, DVB-S, DVB-T, FROM BOUQUET, FROM PROVIDERS, FROM SATELLITES, IP-TV, Iptv, KartinaTV, live-p12, Megaimpuls, Name, Newrus, novotelecom, Number, OrbitalPos, Provider, Reference, Rodnoe, Satellit, Satellite, Sovok, TpansponderInfo, tvshka, unicast, web.tvbox.md, www.youtube.com |
| ServiceOrbitalPosition | Short |
| ServicePosition | Detailed, Gauge, Length, Negate, Plus, Position, Remaining, ShowHours, ShowNoSeconds, Startendtime, Summary |
| ServiceTime | Duration, EndTime, StartTime |
| StaticMultiList |  |
| StaticText |  |
| Streaming |  |
| Streaming2 | default_audio_pid |
| StringList |  |
| StringListSelection |  |
| TemplatedMultiContent | default, fonts, itemHeight, orHorizontal, orVertical, template, templates |
| TextCase | ToLower, ToUpper |
| TransponderInfo | ATSC, detailed_satpos, DVB-C, DVB-T |
| TunerInfo |  |
| VAudioInfo | AudioCodec, AudioIcon, dolbydigital, dolbydigitalplus, dolbytruehd, wma |
| ValueBitTest |  |
| ValueRange |  |
| ValueToPixmap | LanguageCode, Path |
| VfdDisplay | clock, loop, noblink, nozero, number |
| genre |  |
| pstrCnvrt | POSTER |

## Screens

| Class | Skin names looked up | Widgets | Plugin |
|---|---|---|---|
| About | About | AboutHeader (StaticText), AboutScrollLabel (ScrollLabel), BoltVersion (StaticText), CPUspeed (StaticText), ChipsetInfo (StaticText), EnigmaSkin (StaticText), EnigmaVersion (StaticText), FPVersion (StaticText), FlashDate (StaticText), GStreamerVersion (StaticText), HDDHeader (StaticText), Image (Pixmap), ImageType (StaticText), KernelVersion (StaticText), ScreenPath (StaticText), StorageHeader (StaticText), Title (StaticText), TunerHeader (StaticText), ffmpegVersion (StaticText), key_blue (Button), key_green (Button), key_info (StaticText), key_red (Button), key_yellow (Button) |  |
| AdapterSetup | AdapterSetup | Adapter (StaticText), Adaptertext (StaticText), DNS1 (StaticText), DNS1text (StaticText), DNS2 (StaticText), DNS2text (StaticText), Gateway (StaticText), Gatewaytext (StaticText), HelpWindow (Pixmap), IP (StaticText), IPtext (StaticText), Image (Pixmap), Mask (StaticText), Netmasktext (StaticText), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), introduction2 (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| AdapterSetupConfiguration | AdapterSetupConfiguration | IF (StaticText), IFtext (StaticText), Image (Pixmap), ScreenPath (StaticText), Statustext (StaticText), Title (StaticText), description (StaticText), key_help (StaticText), key_red (StaticText), menulist (MenuList), statuspic (MultiPixmap) |  |
| AudioSelection | AudioSelection | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (Boolean), key_green (Boolean), key_menu (StaticText), key_red (Boolean), key_yellow (Boolean), streams (List) |  |
| AutoDiseqc | AutoDiseqc | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), statusbar (StaticText), tunerstatusbar (StaticText) |  |
| AutoInstall | AutoInstall | AboutScrollLabel (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), header (Label), progress (ProgressBar) |  |
| AutoRestoreWizard | AutoRestoreWizard, MessageBox, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| BouquetSelector | BouquetSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (MenuList) |  |
| BufferIndicator | BufferIndicator | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), status (Label) |  |
| ChangePasswordScreen | Setup, ChangePasswordScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| ChannelContextMenu | ChannelContextMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (ChoiceList) |  |
| ChannelSelection | ChannelSelection | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (ServiceList) |  |
| ChannelSelectionBase | ChannelSelectionBase | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), list (ServiceList) |  |
| ChannelSelectionRadio | ChannelSelectionRadio | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (ServiceList) |  |
| ChapterZap | ChapterZap | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), chapter (Label), number (Label) |  |
| ChoiceBox | ChoiceBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), list (ChoiceList), summary_list (StaticText), summary_selection (StaticText), text (Label) |  |
| CiSelection | CiSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), text (Label) |  |
| ClockSkinSelector | ClockSkinSelector, SkinSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), preview (Pixmap), skins (List) |  |
| CommitInfo | CommitInfo, About | AboutScrollLabel (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button) |  |
| Console | Console | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), text (ScrollLabel) |  |
| ContactInfo | ContactInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), manufacturerinfo (StaticText) |  |
| CronTimers | CronTimers | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (StaticText), lab1 (Label), lab2 (Label), labactive (Label), labdisabled (Label), labrun (Label), labstop (Label), list (List) |  |
| CronTimersConfig | Setup, CronTimersConfig | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText) |  |
| DevelopWizard | DevelopWizard, MessageBox, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| Dish | Dish | Dishpixmap (Pixmap), From (Label), Goto (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), posFrom (Label), posGoto (Label), tunerName (Label), turnSpeed (Label), turnTime (Label) |  |
| Dishpip | Dishpip | Dishpixmap (Boolean), From (Label), Frontend (FrontendStatus), Goto (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), posFrom (Label), posGoto (Label), tunerName (Label), turnSpeed (Label), turnTime (Label) |  |
| dummyScreen | dummyScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| DVDOverlay | DVDOverlay | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| DVDPlayer | DVDPlayer | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), angleLabel (Label), anglePix (Pixmap), audioLabel (Label), chapterLabel (Label), key_help (StaticText), subtitleLabel (Label) |  |
| DVDSummary | DVDSummary | Chapter (Label), FullChapters (Label), Image (Pixmap), ScreenPath (StaticText), Time (Label), Title (Label) |  |
| EpgDeleteMsg | MessageBox, EpgDeleteMsg, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| EpgLoadMsg | MessageBox, EpgLoadMsg, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| EpgSaveMsg | MessageBox, EpgSaveMsg, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| EPGSelection | EPGSelectionMulti, EPGSelection | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), date (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), list (EPGList), more_button (Pixmap), more_button_sel (Pixmap), more_text (Label), next_button (Pixmap), next_button_sel (Pixmap), next_text (Label), now_button (Pixmap), now_button_sel (Pixmap), now_text (Label) |  |
| EventViewEPGSelect | EventView, EventViewEPGSelect | Event (Event), FullDescription (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), channel (Label), datetime (Label), duration (Label), epg_description (ScrollLabel), epg_eventname (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| EventViewSimple | EventView, EventViewSimple | Event (Event), FullDescription (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), channel (Label), datetime (Label), duration (Label), epg_description (ScrollLabel), epg_eventname (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| ExtensionsList | ExtensionsList, ChoiceBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), list (ChoiceList), summary_list (StaticText), summary_selection (StaticText), text (Label) |  |
| FactoryReset | MessageBox, FactoryReset, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| FixedMenu | FixedMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (List), title (StaticText) |  |
| FlashImage | FlashImage | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), header (Label), info (Label), progress (ProgressBar) |  |
| Globals | Globals | CurrentTime (Clock), Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| HarddiskConvertExt4Selection | HarddiskConvertExt4Selection, HarddiskSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), key_green (Label), key_red (Label) |  |
| HarddiskFsckSelection | HarddiskFsckSelection, HarddiskSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), key_green (Label), key_red (Label) |  |
| HarddiskSelection | HarddiskSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), key_green (Label), key_red (Label) |  |
| HarddiskSetup | HarddiskSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), bus (Label), capacity (Label), key_green (Label), key_red (Label), model (Label) |  |
| HelpMenu | HelpMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (HelpMenuList), longshift_key0 (Label), longshift_key1 (Label), rc (MultiPixmap) |  |
| HideVBILine | HideVBILine | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| HotkeySetup | HotkeySetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), choosen (ChoiceList), description (Label), key_red (StaticText), list (ChoiceList) |  |
| HotkeySetupSelect | HotkeySetupSelect | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), choosen (ChoiceList), description (Label), h_next (Pixmap), h_prev (Pixmap), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (ChoiceList) |  |
| IncorrectBoxInfoWizard | IncorrectBoxInfoWizard, MessageBox, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| InfoBar | InfoBar | ExtensionsAvailable (Boolean), Image (Pixmap), RecordingPossible (Boolean), ScreenPath (StaticText), ShowAudioOnYellow (Boolean), ShowRecordOnRed (Boolean), ShowTimeshiftOnYellow (Boolean), Title (StaticText), key_help (StaticText) |  |
| InfoBarMoviePlayerSummary | InfoBarMoviePlayerSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| InfoBarSummary | InfoBarSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| InputBox | InputBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), input (Input), key_text (StaticText), text (Label) |  |
| InputDeviceSelection | InputDeviceSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (List) |  |
| InputDeviceSetup | InputDeviceSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| InsertService | InsertService, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| InstallWizard | InstallWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| InstallWizardOpkgUpdater | InstallWizardOpkgUpdater | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), statusbar (StaticText) |  |
| IPv6Setup | IPv6Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| JobView | JobView | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), job_name (StaticText), job_progress (Progress), job_status (StaticText), job_task (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), summary_job_name (StaticText), summary_job_progress (Progress), summary_job_task (StaticText) |  |
| KexecInit | KexecInit, Setup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_green (StaticText), key_red (StaticText) |  |
| LanguageDeleteWizard | LanguageDeleteWizard, MessageBox, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| LanguageSelection | LanguageSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), languages (List) |  |
| LanguageWizard | LanguageWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), languages (List), rc (MultiPixmap), text (Label), wizard (Pixmap) |  |
| LcdSkinSelector | LcdSkinSelector, SkinSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), preview (Pixmap), skins (List) |  |
| LocationBox | LocationBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (StaticText), key_green (Button), key_help (StaticText), key_menu (StaticText), key_red (Button), key_yellow (StaticText), red (Pixmap), target (Label), text (Label), textbook (Label), yellow (Pixmap) |  |
| MainMenu | Menu, MainMenu, menu_ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_next (StaticText), key_previous (StaticText), menu (List), title (StaticText) |  |
| MemoryInfo | MemoryInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), info (Label), key_blue (Label), key_green (Label), key_red (Label), lmemtext (Label), lmemvalue (Label), params (MemoryInfoSkinParams), pfree (Label), pused (Label), rmemtext (Label), rmemvalue (Label), slide (ProgressBar) |  |
| Menu | Menu, menu_ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_next (StaticText), key_previous (StaticText), menu (List), title (StaticText) |  |
| MenuSort | MenuSort, Menu, menu_ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_next (StaticText), key_previous (StaticText), key_red (StaticText), key_yellow (StaticText), menu (List), title (StaticText) |  |
| MenuSummary | MenuSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| MessageBox | MessageBox, MessageBoxSimple | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| MiniDLNASelection | uShareSelection, MiniDLNASelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| MinuteInput | MinuteInput | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), minutes (Input) |  |
| MMIDialog | MMIDialog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), bottom (Label), entries (ConfigList), key_menu (StaticText), subtitle (Label), title (Label) |  |
| MovieBrowserConfiguration | MovieBrowserConfiguration, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| MovieContextMenu | MovieContextMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (ChoiceList) |  |
| MovieContextMenuSummary | MovieContextMenuSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), selected (StaticText) |  |
| MoviePlayer | MoviePlayer | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_help (StaticText), speed (Label), state (Label), statusicon (MultiPixmap) |  |
| MovieSelection | MovieSelectionSlim, MovieSelection | DescriptionBorder (Pixmap), Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), chosenletter (Label), freeDiskSpace (DiskInfo), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), list (MovieList), movie_off (MultiPixmap), movie_sort (MultiPixmap), moviedetails (Label), waitingtext (Label) |  |
| MovieSelectionSummary | MovieSelectionSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), name (StaticText) |  |
| MultibootSelection | MultibootSelection, Setup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ChoiceList), description (Label), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (ChoiceList) |  |
| Mute | Mute | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| NetworkAdapterSelection | NetworkAdapterSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (List) |  |
| NetworkAdapterTest | NetworkAdapterTest | Adapter (MultiColorLabel), AdapterInfo (MultiPixmap), AdapterInfo_OK (Pixmap), AdapterInfo_Text (MultiColorLabel), Adaptertext (MultiColorLabel), DNS (MultiColorLabel), DNSInfo (MultiPixmap), DNSInfo_Check (MultiPixmap), DNSInfo_Text (MultiColorLabel), DNStext (MultiColorLabel), Dhcp (MultiColorLabel), DhcpInfo (MultiPixmap), DhcpInfo_Check (MultiPixmap), DhcpInfo_Text (MultiColorLabel), Dhcptext (MultiColorLabel), EditSettingsButton (MultiPixmap), EditSettings_Text (MultiColorLabel), IP (MultiColorLabel), IPInfo (MultiPixmap), IPInfo_Check (MultiPixmap), IPInfo_Text (MultiColorLabel), IPtext (MultiColorLabel), Image (Pixmap), InfoText (Label), InfoTextBorder (Pixmap), Network (MultiColorLabel), NetworkInfo (MultiPixmap), NetworkInfo_Check (MultiPixmap), NetworkInfo_Text (MultiColorLabel), Networktext (MultiColorLabel), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| NetworkAfp | NetworkAfp | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostartstatus_summary (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), status_summary (StaticText) |  |
| NetworkFtp | NetworkFTP, NetworkFtp | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label) |  |
| NetworkInadyn | NetworkInadyn | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), alias (Label), autostart (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), labactive (Label), labalias (Label), labdisabled (Label), labpass (Label), labrun (Label), labstop (Label), labsys (Label), labtime (Label), labuser (Label), password (Label), sactive (Pixmap), sinactive (Pixmap), status (Label), system (Label), time (Label), username (Label) |  |
| NetworkInadynLog | NetworkInadynLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), infotext (ScrollLabel) |  |
| NetworkInadynSetup | NetworkInadynSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (Label), key_yellow (StaticText) |  |
| NetworkMacSetup | NetworkMacSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| NetworkMiniDLNA | NetworkMiniDLNA | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostart (Label), dlna (Label), dlnaactive (Pixmap), dlnainactive (Pixmap), iface (Label), inotify (Label), inotifyactive (Pixmap), inotifyinactive (Pixmap), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), labactive (Label), labdisabled (Label), labiface (Label), labport (Label), labrun (Label), labserialno (Label), labsharedir (Label), labstop (Label), labuser (Label), port (Label), serialno (Label), sharedir (Label), status (Label), tivo (Label), tivoactive (Pixmap), tivoinactive (Pixmap), username (Label) |  |
| NetworkMiniDLNALog | NetworkInadynLog, NetworkMiniDLNALog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), infotext (ScrollLabel) |  |
| NetworkMiniDLNASetup | NetworkuShareSetup, NetworkMiniDLNASetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText) |  |
| NetworkMountsMenu | NetworkMountsMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_help (StaticText), key_red (StaticText), menulist (MenuList) |  |
| NetworkNfs | NetworkNfs | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), lab3 (Label), lab4 (Label), labactive (Label), labrun (Label), labstop (Label) |  |
| NetworkOpenvpn | NetworkOpenvpn | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labconfig (Label), labconfigfilename (Label), labrun (Label), labstop (Label) |  |
| NetworkPassword | NetworkPassword | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| NetworkSABnzbd | NetworkSABnzbd | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostartstatus_summary (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), status_summary (StaticText) |  |
| NetworkSamba | NetworkSamba | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label) |  |
| NetworkSambaLog | NetworkLog, NetworkSambaLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), infotext (ScrollLabel) |  |
| NetworkSambaLog | NetworkInadynLog, NetworkSambaLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), infotext (ScrollLabel) |  |
| NetworkSATPI | NetworkSATPI | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostartstatus_summary (StaticText), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), status_summary (StaticText) |  |
| NetworkServicesSummary | NetworkServicesSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostartstatus_summary (StaticText), status_summary (StaticText), title (StaticText) |  |
| NetworkTelnet | NetworkTelnet | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label) |  |
| NetworkuShare | NetworkuShare | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostart (Label), dlna (Label), dlnaactive (Pixmap), dlnainactive (Pixmap), iface (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), labactive (Label), labdisabled (Label), labiface (Label), labport (Label), labrun (Label), labsharedir (Label), labstop (Label), labtelnetport (Label), labuser (Label), port (Label), sharedir (Label), status (Label), telnet (Label), telnetactive (Pixmap), telnetinactive (Pixmap), telnetport (Label), username (Label), web (Label), webactive (Pixmap), webinactive (Pixmap), xbox (Label), xboxactive (Pixmap), xboxinactive (Pixmap) |  |
| NetworkuShareLog | NetworkInadynLog, NetworkuShareLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), infotext (ScrollLabel) |  |
| NetworkuShareSetup | NetworkuShareSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText) |  |
| NetworkVpnLog | NetworkInadynLog, NetworkVpnLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), infotext (ScrollLabel) |  |
| NimSelection | NimSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_info (StaticText), nimlist (List) |  |
| NimSetup | NimSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| NumberZap | NumberZap | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), channel (Label), channel_summary (StaticText), number (Label), number_summary (StaticText), servicename (Label), servicename_summary (StaticText) |  |
| NumericalTextInputHelpDialog | NumericalTextInputHelpDialog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), help1 (Label), help2 (Label) |  |
| OMMetrixWeatherSetup | OMMetrixWeatherSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| Opkg | Opkg | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| ParentalControlSetup | ParentalControlSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| PermanentPinEntry | ParentalControlChangePin, Setup, PermanentPinEntry | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| PictureInPicture | PictureInPicture | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), video (VideoWindow) |  |
| PictureInPictureZapping | PictureInPictureZapping | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| PinInput | PinInputPopup, PinInput | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), input (Input), key_text (StaticText), service (Label), text (Label), tries (Label) |  |
| PiPSetup | PiPSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (Label) |  |
| PluginBrowser | PluginBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), green (Label), key_green (Label), key_menu (StaticText), key_red (Label), list (PluginList), red (Label) |  |
| PluginBrowserSummary | PluginBrowserSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), desc (StaticText), entry (StaticText) |  |
| PluginDownloadBrowser | PluginDownloadBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), list (PluginList), text (Label) |  |
| ProcessingScreen | Processing, ProcessingScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), progress (ProgressBar) |  |
| PVRState | PVRState | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), speed (Label), state (Label), statusicon (MultiPixmap) |  |
| QuickSubtitlesConfigMenu | QuickSubtitlesConfigMenu | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), videofps (Label) |  |
| QuitMainloopScreen | QuitMainloopScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (Label) |  |
| RadioInfoBar | RadioInfoBar | Image (Pixmap), RdsDecoder (RdsDecoder), ScreenPath (StaticText), Title (StaticText) |  |
| RassInteractive | RassInteractive | Image (Pixmap), Marker (Label), ScreenPath (StaticText), Title (StaticText), subpages_1 (Pixmap), subpages_2 (Pixmap), subpages_3 (Pixmap), subpages_4 (Pixmap), subpages_5 (Pixmap), subpages_6 (Pixmap), subpages_7 (Pixmap), subpages_8 (Pixmap), subpages_9 (Pixmap) |  |
| RdsInfoDisplay | RdsInfoDisplay | Image (Pixmap), RadioText (Label), RassLogo (Pixmap), RtpText (Label), ScreenPath (StaticText), Title (StaticText) |  |
| RdsInfoDisplaySummary | RdsInfoDisplaySummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), message (StaticText) |  |
| RecordPathsSettings | RecordPathsSettings, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| RecordTimerEntry | RecordTimerEntry | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| RemoteControlType | RemoteControlType, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| ScanSetup | ScanSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| ScanSimple | ScanSimple, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), footer (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| Scart | Scart | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| Screensaver | Screensaver | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), picture (Pixmap) |  |
| ScreenSummary | ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| SecondInfoBar | SecondInfoBar | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| SelectImage | SelectImage | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_blue (StaticText), key_green (StaticText), key_red (StaticText), list (ChoiceList) |  |
| SelectSatsEntryScreen | SelectSatsEntryScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hint (Label), key_blue (Button), key_green (Button), key_red (Button), key_yellow (Button), list (SelectionList) |  |
| ServiceInfo | ServiceInfoSimple, ServiceInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), red (Label), yellow (Label) |  |
| ServiceScan | ServiceScan | FrontendInfo (FrontendInfo), Image (Pixmap), ScreenPath (StaticText), Title (Label), key_green (Label), key_red (Label), network (Label), pass (Label), scan (CScan), scan_progress (ProgressBar), scan_state (Label), servicelist (FIFOList), transponder (Label) |  |
| ServiceScanSummary | ServiceScanSummary | Image (Pixmap), ScreenPath (StaticText), Service (Label), Title (Label), scan_progress (ProgressBar) |  |
| SessionGlobals | SessionGlobals | CurrentService (CurrentService), Event_Next (EventInfo), Event_Now (EventInfo), FrontendInfo (FrontendInfo), FrontendStatus (FrontendStatus), Image (Pixmap), RecordState (RecordState), ScreenPath (StaticText), Standby (Boolean), Title (StaticText), TunerInfo (TunerInfo), VideoPicture (Source) |  |
| Setup | Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| SetupFallbacktuner | SetupFallbacktuner, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| SetupSummary | SetupSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), SetupEntry (StaticText), SetupTitle (StaticText), SetupValue (StaticText), Title (StaticText), entry (StaticText), value (StaticText) |  |
| SimpleChannelSelection | SimpleChannelSelection | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), list (ServiceList) |  |
| SimpleSummary | SimpleSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| SkinSelector | SkinSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), preview (Pixmap), skins (List) |  |
| SkinSelectorSummary | SkinSelectorSummary | Image (Pixmap), Name (StaticText), ScreenPath (StaticText), Title (StaticText) |  |
| SleepTimerEdit | SleepTimerSetup, Setup, SleepTimerEdit | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| SoftcamSetup | SoftcamSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), info (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| Standby | Standby | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| StandbyScreen | Standby, StandbyScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| StandbySummary | StandbySummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| StartWizard | StartWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backtext (Label), config (ConfigList), languagetext (Label), list (List), nexttext (Label), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) |  |
| StreamingClientsInfo | StreamingClientsInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), liste (StaticText), total (StaticText) |  |
| SubservicesQuickzap | SubservicesQuickzap | CurrentSubserviceNumber (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| SubtitleDisplay | SubtitleDisplay | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| SubtitleSelection | AudioSelection, SubtitleSelection | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (Boolean), key_green (Boolean), key_menu (StaticText), key_red (Boolean), key_yellow (Boolean), streams (List) |  |
| SwitchToAndroid | SwitchToAndroid | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| SystemNetworkInfo | SystemNetworkInfo, WlanStatus | AboutScrollLabel (ScrollLabel), BSSID (StaticText), ESSID (StaticText), IF (StaticText), IFtext (StaticText), Image (Pixmap), LabelBSSID (StaticText), LabelBitrate (StaticText), LabelESSID (StaticText), LabelEnc (StaticText), LabelQuality (StaticText), LabelSignal (StaticText), ScreenPath (StaticText), Title (StaticText), bitrate (StaticText), enc (StaticText), key_red (StaticText), quality (StaticText), signal (StaticText) |  |
| TextBox | TextBoxPigLess, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| TimeDateInput | TimeDateInput, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| TimerEditList | TimerEditList | Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), description (Label), event_nr (Label), key_blue (StaticText), key_green (StaticText), key_info (StaticText), key_red (StaticText), key_yellow (StaticText), timerlist (TimerList) |  |
| TimerEntry | TimerEntry | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| TimerLog | TimerLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), logentry (Label), loglist (MenuList) |  |
| TimerSanityConflict | TimerEditList, TimerSanityConflict | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), timerlist (TimerList) |  |
| TimerSelection | TimerSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), timerlist (TimerList) |  |
| TimeshiftLive | TimeshiftLive | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| TimeshiftLocationBox | LocationBox, TimeshiftLocationBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (StaticText), key_green (Button), key_help (StaticText), key_menu (StaticText), key_red (Button), key_yellow (StaticText), red (Pixmap), target (Label), text (Label), textbook (Label), yellow (Pixmap) |  |
| TimeshiftState | TimeshiftState | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), speed (Label), state (Label), statusicon (MultiPixmap) |  |
| TranslationInfo | TranslationInfo | AboutScrollLabel (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| Troubleshoot | Troubleshoot | AboutScrollLabel (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Button), key_red (Button) |  |
| TryQuitMainloop | MessageBoxSimple, TryQuitMainloop, MessageBox | ErrorPixmap (Pixmap), Image (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), key_help (StaticText), list (MenuList), selectedChoice (StaticText), text (Label) |  |
| UnhandledKey | UnhandledKey | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), UnhandledKeyPixmap (Pixmap) |  |
| UpdatePlugin | UpdatePlugin | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) |  |
| uShareSelection | uShareSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| VideoMode | VideoMode | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), videomode (Label) |  |
| VirtualKeyBoard | VirtualKeyBoard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_red (StaticText), key_text (StaticText), key_yellow (StaticText), language (Label), list (VirtualKeyBoardList), locale (Label), mode (Label), prompt (Label), text (Input) |  |
| VirtualKeyBoardSummary | VirtualKeyBoardSummary, PluginBrowserSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), entry (StaticText) |  |
| Volume | Volume | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VolumeText (Label) |  |
| Wizard | Wizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ConfigList), list (List), step (Label), stepslider (Slider), text (Label) |  |
| WizardLanguage | WizardLanguage | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backtext (Label), config (ConfigList), languagetext (Label), list (List), nexttext (Label), step (Label), stepslider (Slider), text (Label) |  |
| WizardSummary | WizardSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (StaticText) |  |
| CutListContextMenu | CutListContextMenu, Menu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (List), title (StaticText) | Extensions/CutListEditor |
| CutListContextMenu | Menu, CutListContextMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (List), title (StaticText) | Extensions/CutListEditor |
| CutListEditor | CutListEditor | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText) | Extensions/CutListEditor |
| CutListEditor | CutListEditor | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText) | Extensions/CutListEditor |
| CutlistReader | CutlistReader | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText) | Extensions/DVDBurn |
| DVDMovieSelection | MovieSelection, DVDMovieSelection, MovieSelectionSlim | DescriptionBorder (Pixmap), Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), chosenletter (Label), freeDiskSpace (DiskInfo), key_blue (StaticText), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (MovieList), movie_off (MultiPixmap), movie_sort (MultiPixmap), moviedetails (Label), waitingtext (Label) | Extensions/DVDBurn |
| FileBrowser | FileBrowser_DVDBurn, FileBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText) | Extensions/DVDBurn |
| MediumToolbox | MediumToolbox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), details (ScrollLabel), info (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), space_bar (Progress), space_label (StaticText) | Extensions/DVDBurn |
| ProjectSettings | ProjectSettings | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), info (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | Extensions/DVDBurn |
| TitleCutter | TitleCutter | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText) | Extensions/DVDBurn |
| TitleList | MovieSelection, TitleList | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), error_label (StaticText), hint (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), marker_bludisc (StaticText), marker_dual (StaticText), marker_dvd (StaticText), marker_single (StaticText), medium_label (MultiColorLabel), space_bar_bludisc (Progress), space_bar_dual (Progress), space_bar_single (Progress), space_label (StaticText), title_label (StaticText), titles (List) | Extensions/DVDBurn |
| TitleProperties | TitleProperties | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), serviceinfo (StaticText), thumbnail (Pixmap) | Extensions/DVDBurn |
| ArchiverInfoScreen | ArchiverInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| ArchiverMenuScreen | ArchiverMenuScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| Console | Console | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Label), key_red (Label), summary_description (StaticText), text (ScrollLabel) | Extensions/FileCommander |
| FileCommanderContextMenu | FileCommanderContextMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (ChoiceList) | Extensions/FileCommander |
| FileCommanderFileStatInfo | FileCommanderFileStatInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), filename (Label), link_label (Label), link_sep (Label), link_value (Label), list (List) | Extensions/FileCommander |
| FileCommanderScreen | FileCommanderScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), list_left (FileList), list_left_head1 (Label), list_left_head2 (List), list_right (FileList), list_right_head1 (Label), list_right_head2 (List), sort_left (Label), sort_right (Label) | Extensions/FileCommander |
| FileCommanderScreenFileSelect | FileCommanderScreenFileSelect | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), list_left (MultiFileSelectList), list_left_head1 (Label), list_left_head2 (List), list_right (FileList), list_right_head1 (Label), list_right_head2 (List), sort_left (Label), sort_right (Label) | Extensions/FileCommander |
| FileCommanderSetup | FileCommanderSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), help (Label), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText) | Extensions/FileCommander |
| GunzipMenuScreen | ArchiverMenuScreen, GunzipMenuScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| ImageViewer | ImageViewer | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), icon (Pixmap), image (Pixmap), key_help (StaticText), message (StaticText), status (Pixmap) | Extensions/FileCommander |
| InputBoxWide | InputBoxWide | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), input (Input), key_text (StaticText), text (Label) | Extensions/FileCommander |
| ipkMenuScreen | ipkMenuScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| RarMenuScreen | ArchiverMenuScreen, RarMenuScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| TarMenuScreen | ArchiverMenuScreen, TarMenuScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| TaskListScreen | TaskListScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), tasklist (List) | Extensions/FileCommander |
| UnpackInfoScreen | ArchiverInfoScreen, UnpackInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| UnpackInfoScreen | ArchiverInfoScreen, UnpackInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| UnpackInfoScreen | UnpackInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| UnpackInfoScreen | ArchiverInfoScreen, UnpackInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| UnpackInfoScreen | ArchiverInfoScreen, UnpackInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| UnzipMenuScreen | ArchiverMenuScreen, UnzipMenuScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list_left_head (Label) | Extensions/FileCommander |
| vEditor | vEditorScreen, vEditor | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), filedata (MenuList), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), list_head (Label) | Extensions/FileCommander |
| GraphMultiEPG | GraphMultiEPGList, GraphMultiEPG | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (EPGList), timeline_now (Pixmap), timeline_text (TimelineText) | Extensions/GraphMultiEPG |
| GraphMultiEpgSetup | GraphMultiEpgSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | Extensions/GraphMultiEPG |
| DirectoryBrowser | MediaPlayerDirectoryBrowser, FileBrowser, DirectoryBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText) | Extensions/MediaPlayer |
| MediaPlayer | MediaPlayer | Image (Pixmap), PositionGauge (ServicePositionGauge), ScreenPath (StaticText), Title (StaticText), album (Label), albumtext (Label), artist (Label), artisttext (Label), coverArt (MediaPixmap), currenttext (Label), genre (Label), genretext (Label), key_help (StaticText), repeat (MultiPixmap), title (Label), titletext (Label), year (Label), yeartext (Label) | Extensions/MediaPlayer |
| MediaPlayerInfoBar | MoviePlayer, MediaPlayerInfoBar | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | Extensions/MediaPlayer |
| MediaPlayerLCDScreen | MediaPlayerLCDScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text1 (Label), text3 (Label), text4 (Label) | Extensions/MediaPlayer |
| MediaPlayerSettings | MediaPlayerSettings, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | Extensions/MediaPlayer |
| Pic_Exif | Pic_Exif | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), menu (List) | Extensions/PicturePlayer |
| Pic_Full_View | Pic_Full_View | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), file (StaticText), pic (Pixmap), play_icon (Pixmap), point (Pixmap) | Extensions/PicturePlayer |
| Pic_Setup | PicturePlayerSetup, Setup, Pic_Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | Extensions/PicturePlayer |
| Pic_Thumb | Pic_Thumb | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), frame (MovingPixmap) | Extensions/PicturePlayer |
| picshow | picshow | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), label (StaticText), thn (Pixmap) | Extensions/PicturePlayer |
| CableScanAutoScreen | Standby, CableScanAutoScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/CableScan |
| CableScanScreen | CableScanScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/CableScan |
| CableScanStatus | CableScanStatus | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), frontend (Pixmap), scan (CableScan), scan_progress (ProgressBar), scan_state (Label) | SystemPlugins/CableScan |
| CAidSelect | CAidSelect | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_green (StaticText), key_red (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| CIconfigMenu | CIconfigMenu | CAidList (StaticText), CAidList_desc (StaticText), Image (Pixmap), ScreenPath (StaticText), ServiceList_desc (StaticText), ServiceList_info (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| CIselectMainMenu | CIselectMainMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| easyCIconfigMenu | easyCIconfigMenu | CAidList (StaticText), CAidList_desc (StaticText), Image (Pixmap), ScreenPath (StaticText), ServiceList_desc (StaticText), ServiceList_info (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| myChannelSelection | myChannelSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (ServiceList) | SystemPlugins/CommonInterfaceAssignment |
| myProviderSelection | myProviderSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (ServiceList) | SystemPlugins/CommonInterfaceAssignment |
| BackupSetup | BackupSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backup (Pixmap), backuptext (Label), cancel (Pixmap), canceltext (Label), config (ConfigList), ok (Pixmap), oktext (Label), restore (Pixmap), restoretext (Label) | SystemPlugins/ConfigurationBackup |
| RestoreMenu | RestoreMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), cancel (Pixmap), canceltext (Label), filelist (MenuList), restore (Pixmap), restoretext (Label) | SystemPlugins/ConfigurationBackup |
| DefaultServiceScan | DefaultServiceScan | FrontendInfo (FrontendInfo), Image (Pixmap), ScreenPath (StaticText), Title (Label), key_green (Label), key_red (Label), network (Label), pass (Label), scan (CScan), scan_progress (ProgressBar), scan_state (Label), servicelist (FIFOList), transponder (Label) | SystemPlugins/DefaultServicesScanner |
| DefaultServicesScannerPlugin | DefaultServicesScannerPlugin, ScanSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/DefaultServicesScanner |
| ExtraActionBox | ExtraActionBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), logo (Pixmap), message (Label) | SystemPlugins/DeviceManager |
| ExtraMessageBox | ExtraMessageBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (List), message (Label) | SystemPlugins/DeviceManager |
| HddFastRemove | HddFastRemove | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_red (Button), menu (List) | SystemPlugins/DeviceManager |
| HddInfo | HddInfo | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), cylinders (Label), firmware (Label), heads (Label), key_blue (StaticText), key_green (Button), key_menu (StaticText), key_red (Button), key_yellow (StaticText), model (Label), readCache (Label), readDisk (Label), sectors (Label), serial (Label), temp (Label) | SystemPlugins/DeviceManager |
| HddMount | HddMount | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_red (Button), key_yellow (Button), menu (MenuList) | SystemPlugins/DeviceManager |
| HddPartitions | HddPartitions | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_red (Button), key_yellow (Button), label_disk (Label), menu (List) | SystemPlugins/DeviceManager |
| HddSetup | HddSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_red (Button), key_yellow (Button), menu (List) | SystemPlugins/DeviceManager |
| DiseqcTester | DiseqcTester | CmdText (StaticText), Failed (Label), Image (Pixmap), Not_tested (Label), Overall_progress (Label), Progress (Label), ScreenPath (StaticText), Succeeded (Label), Title (StaticText), With_errors (Label), failed_counter (StaticText), overall_progress (Progress), progress_list (List), sub_progress (Progress), succeeded_counter (StaticText), untestable_counter (StaticText), witherrors_counter (StaticText) | SystemPlugins/DiseqcTester |
| DiseqcTesterNimSelection | DiseqcTesterNimSelection, NimSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_info (StaticText), nimlist (List) | SystemPlugins/DiseqcTester |
| DiseqcTesterTestTypeSelection | DiseqcTesterTestTypeSelection, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/DiseqcTester |
| FCCSetup | FCCSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/FastChannelChange |
| FastScanAutoScreen | Standby, FastScanAutoScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/FastScan |
| FastScanScreen | FastScanScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/FastScan |
| FastScanStatus | FastScanStatus | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), frontend (Pixmap), scan_progress (ProgressBar), scan_state (Label) | SystemPlugins/FastScan |
| GBAspectRatioSwitchSetup | GBAspectRatioSwitchSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), buttongreen (Label), buttonred (Label), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), label (Label) | SystemPlugins/GBAspectRatioSwitch |
| HdmiCECSetupScreen | Setup, HdmiCECSetupScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/HdmiCEC |
| OpkgInstaller | OpkgInstaller | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/Hotplug |
| NetworkWizard | NetworkWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), backtext (Label), config (ConfigList), languagetext (Label), list (List), nexttext (Label), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) | SystemPlugins/NetworkWizard |
| auto3D | auto3D | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | SystemPlugins/OSD3DSetup |
| OSD3DSetupScreen | OSD3DSetupScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText) | SystemPlugins/OSD3DSetup |
| OverscanWizard | OverscanWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/OSDPositionSetup |
| ONIDTSIDScreen | ONIDTSIDScreen, TunerScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/PositionerSetup |
| PositionerSetup | PositionerSetup | AGC (Label), BER (Label), FEC (Label), Frequency (Label), Image (Pixmap), Lock (Label), SNR (Label), ScreenPath (StaticText), Symbolrate (Label), Title (StaticText), agc_bar (TunerInfo), agc_percentage (TunerInfo), ber_bar (TunerInfo), ber_value (TunerInfo), fec_value (Label), frequency_value (Label), key_info (StaticText), key_menu (StaticText), list (ConfigList), lock_off (Pixmap), lock_on (Pixmap), lock_state (TunerInfo), rotorstatus (Label), snr_bar (TunerInfo), snr_db (TunerInfo), snr_percentage (TunerInfo), status_bar (Label), symbolrate_value (Label) | SystemPlugins/PositionerSetup |
| PositionerSetupLog | PositionerSetupLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_red (Button), list (ScrollLabel) | SystemPlugins/PositionerSetup |
| RotorNimSelection | RotorNimSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), nimlist (MenuList) | SystemPlugins/PositionerSetup |
| TunerScreen | TunerScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/PositionerSetup |
| SecParameterSetup | SecParameterSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/SatelliteEquipmentControl |
| Satfinder | Satfinder, ScanSetup, Setup | Frontend (FrontendStatus), HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/Satfinder |
| SoftcamStartup | SoftcamStartup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText) | SystemPlugins/SoftcamStartup |
| BackupScreen | BackupScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/SoftwareManager |
| BackupSelection | BackupSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/SoftwareManager |
| ImageBackup | ImageBackup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ChoiceList), description (StaticText), key_green (StaticText), key_red (StaticText), options (StaticText) | SystemPlugins/SoftwareManager |
| ImageWizard | ImageWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backtext (Label), config (ConfigList), languagetext (Label), list (List), nexttext (Label), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) | SystemPlugins/SoftwareManager |
| installedPlugins | installedPlugins | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), label (Label), summary_description (StaticText) | SystemPlugins/SoftwareManager |
| OPKGMenu | OPKGMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), filelist (MenuList), key_green (StaticText), key_red (StaticText) | SystemPlugins/SoftwareManager |
| OPKGSource | OPKGSource | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), text (Input) | SystemPlugins/SoftwareManager |
| PacketManager | PacketManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), list (List) | SystemPlugins/SoftwareManager |
| PluginDetails | PluginDetails | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), author (StaticText), detailtext (ScrollLabel), divpic (Pixmap), key_green (StaticText), key_red (StaticText), screenshot (Pixmap), statuspic (Pixmap) | SystemPlugins/SoftwareManager |
| PluginManager | PluginManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (List), status (StaticText) | SystemPlugins/SoftwareManager |
| PluginManagerHelp | PluginManagerHelp | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), list (List), status (StaticText) | SystemPlugins/SoftwareManager |
| PluginManagerInfo | PluginManagerInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), list (List), status (StaticText) | SystemPlugins/SoftwareManager |
| RestartNetwork | RestartNetwork | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), label (Label), summary_description (StaticText) | SystemPlugins/SoftwareManager |
| RestoreMenu | RestoreMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), filelist (MenuList), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), summary_description (StaticText) | SystemPlugins/SoftwareManager |
| RestorePlugins | RestorePlugins | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Button), key_red (Button), menu (List), summary_description (StaticText) | SystemPlugins/SoftwareManager |
| RestoreScreen | RestoreScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/SoftwareManager |
| SoftwareManagerInfo | SoftwareManagerInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (List) | SystemPlugins/SoftwareManager |
| SoftwareManagerSetup | SoftwareManagerSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/SoftwareManager |
| UpdatePluginMenu | UpdatePluginMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), menu (List), status (StaticText) | SystemPlugins/SoftwareManager |
| SwapManager | SwapManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), active (Label), autostart_off (Pixmap), autostart_on (Pixmap), inactive (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), lab3 (Label), lab4 (Label), labplace (Label), labsize (Label), swapactive_summary (StaticText), swapname_summary (StaticText) | SystemPlugins/SwapManager |
| VideoClippingCoordinates | VideoClippingCoordinates | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Button), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Button) | SystemPlugins/VideoClippingSetup |
| VideoEnhancementPreview | VideoEnhancementPreview | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/VideoEnhancement |
| VideoEnhancementSetup | VideoEnhancementSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/VideoEnhancement |
| FullHDTestScreen | FullHDTestScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | SystemPlugins/VideoTune |
| FullUHDTestScreen | FullUHDTestScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | SystemPlugins/VideoTune |
| OverscanTestScreen | OverscanTestScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | SystemPlugins/VideoTune |
| PixelsTestScreen | PixelsTestScreen | Canvas (CanvasSource), Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | SystemPlugins/VideoTune |
| VideoFinetune | VideoFinetune | Canvas (CanvasSource), Image (Pixmap), ScreenPath (StaticText), Title (StaticText) | SystemPlugins/VideoTune |
| AudioSetup | AudioSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/Videomode |
| VideoSetup | VideoSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText) | SystemPlugins/Videomode |
| VideoWizard | VideoWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backtext (Label), config (ConfigList), languagetext (Label), list (List), nexttext (Label), portpic (Pixmap), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) | SystemPlugins/Videomode |
| VideoWizardSummary | VideoWizardSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (StaticText) | SystemPlugins/Videomode |
| WlanScan | WlanScan | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), info (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (List) | SystemPlugins/WirelessLan |
| WlanStatus | WlanStatus | BSSID (StaticText), ESSID (StaticText), IF (StaticText), IFtext (StaticText), Image (Pixmap), LabelBSSID (StaticText), LabelBitrate (StaticText), LabelESSID (StaticText), LabelEnc (StaticText), LabelQuality (StaticText), LabelSignal (StaticText), ScreenPath (StaticText), Statustext (StaticText), Title (StaticText), bitrate (StaticText), enc (StaticText), key_red (StaticText), quality (StaticText), signal (StaticText), statuspic (MultiPixmap) | SystemPlugins/WirelessLan |
