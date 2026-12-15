# Skin catalog - openvix

Source: branch `Developer`, commit of 2026-12-15

| Item | Count |
|---|---|
| skin.py attributes | 99 |
| XML tags read by skin.py | 36 |
| Renderer | 26 |
| Converter | 55 |
| Sources | 21 |
| Screens (core) | 246 |
| Screens (plugins) | 86 |
| Screens with a default skin | 34 |
| Screens in data/ XML files (TV) | 0 |
| Screens in data/ XML files (display/LCD) | 120 |

## skin.py attributes

`align`, `alphaBlend`, `alphatest`, `animationMode`, `animationPaused`, `backgroundColor`, `backgroundColorSelected`, `backgroundCrypted`, `backgroundEncrypted`, `backgroundGradient`, `backgroundGradientSelected`, `backgroundNotCrypted`, `backgroundPixmap`, `borderColor`, `borderWidth`, `carousel`, `carouselCenterHeight`, `carouselCenterWidth`, `carouselFocus`, `carouselZoom`, `colposition`, `conditional`, `connection`, `cornerRadius`, `dividechar`, `ellipsis`, `enableWrapAround`, `flags`, `font`, `foregroundColor`, `foregroundColorSelected`, `foregroundCrypted`, `foregroundEncrypted`, `foregroundNotCrypted`, `halign`, `headerBackgroundColor`, `headerFont`, `headerForegroundColor`, `headerHalign`, `headerHeight`, `headerLineColor`, `headerLineMargin`, `headerLineStyle`, `headerLineThickness`, `headerTextOffset`, `headerValign`, `hidePointerOnZeroLength`, `itemCornerRadius`, `itemCornerRadiusSelected`, `itemGradient`, `itemGradientSelected`, `itemHeight`, `itemSpacing`, `itemSpacingX`, `itemSpacingY`, `itemWidth`, `listOrientation`, `noWrap`, `objectTypes`, `objectTypesInverted`, `orientation`, `pixmap`, `pointer`, `position`, `resolution`, `scale`, `scaleFlags`, `scrollbarBackgroundPicture`, `scrollbarbackgroundPixmap`, `scrollbarMode`, `scrollbarSliderBorderColor`, `scrollbarSliderBorderWidth`, `scrollbarSliderForegroundColor`, `scrollbarSliderPicture`, `scrollbarWidth`, `scrollType`, `secondfont`, `seek_pointer`, `selectionDisabled`, `selectionPixmap`, `selectionPixmapLarge`, `selectionZoom`, `shadowColor`, `shadowOffset`, `size`, `sliderPixmap`, `spacing`, `split`, `stack`, `stackCross`, `stackFill`, `text`, `textOffset`, `title`, `transparent`, `valign`, `widgetBorderColor`, `widgetBorderWidth`, `zPosition`

## Accepted values per attribute

| Attribute | Values |
|---|---|
| `alphaBlend` | enabled, on, true, yes |
| `alphatest` | blend, off, on |
| `animationMode` | disable, disable_onhide, disable_onshow, off, offhide, offshow, onhide, onshow |
| `applyAll` | pixmap, scale |
| `backgroundColor` | horizontal, vertical |
| `backgroundColorSelected` | horizontal, vertical |
| `backgroundGradient` | horizontal, vertical |
| `backgroundGradientSelected` | horizontal, vertical |
| `carousel` | enabled, on, true, yes |
| `carouselFocus` | center, centre, middle |
| `cornerRadius` | bottom, bottomLeft, bottomRight, left, right, top, topLeft, topRight |
| `ellipsis` | enabled, on, true, yes |
| `enableWrapAround` | enabled, on, true, yes |
| `foregroundColor` | horizontal, vertical |
| `halign` | block, center, left, right |
| `headerHalign` | block, center, left, right |
| `headerLineStyle` | bottom, none, split, top |
| `headerValign` | bottom, center, top |
| `hidePointerOnZeroLength` | enabled, on, true, yes |
| `itemCornerRadius` | bottom, bottomLeft, bottomRight, left, right, top, topLeft, topRight |
| `itemCornerRadiusSelected` | bottom, bottomLeft, bottomRight, left, right, top, topLeft, topRight |
| `itemGradient` | horizontal, vertical |
| `itemGradientSelected` | horizontal, vertical |
| `listOrientation` | grid, horizontal, orGrid, orHorizontal, orVertical, vertical |
| `noWrap` | enabled, on, true, yes |
| `orientation` | orBottomToTop, orHorizontal, orLeftToRight, orRightToLeft, orTopToBottom, orVertical |
| `scale` | enabled, on, true, yes |
| `scaleFlags` | moveCenter, moveCenterBottom, moveCenterTop, moveLeftBottom, moveLeftCenter, moveLeftTop, moveRightBottom, moveRightCenter, moveRightTop, none, scale, scaleCenter, scaleCenterBottom, scaleCenterTop, scaleKeepAspect, scaleLeftBottom, scaleLeftCenter, scaleLeftTop, scaleRightBottom, scaleRightCenter, scaleRightTop |
| `scrollbarMode` | showAlways, showLeft, showNever, showOnDemand, showTop |
| `scrollType` | item, page |
| `selectionDisabled` | enabled, on, true, yes |
| `stackCross` | bottom, center, left, right, top |
| `stackFill` | enabled, on, true, yes |
| `transparent` | enabled, on, true, yes |
| `valign` | bottom, center, top |

Legacy aliases (old name -> current name): `scrollbarSliderPicture` -> `sliderPixmap`, `scrollbarBackgroundPicture` -> `scrollbarbackgroundPixmap`

Accepted coordinate tokens: `e` `center` `c` `w` `h` `%` `f` `*`

## Skin parameters read by the code (90)

| Parameter | Used in |
|---|---|
| `AllowUserDatesAndTimes` | image:Components/UsageConfig.py |
| `AllowUserDatesAndTimesDisplay` | image:Components/UsageConfig.py |
| `AutoscaleSVG` | image:Tools/LoadPixmap.py |
| `AutotimerListChannels` | image:skin.py |
| `AutotimerListDays` | image:skin.py |
| `AutotimerListHasTimespan` | image:skin.py |
| `AutotimerListIcon` | image:skin.py |
| `AutotimerListRectypeicon` | image:skin.py |
| `AutotimerListTimerName` | image:skin.py |
| `AutotimerListTimespan` | image:skin.py |
| `ChoicelistDash` | image:Components/ChoiceList.py, image:Screens/OScamInfo.py |
| `ChoicelistIcon` | image:Screens/OScamInfo.py |
| `ChoicelistName` | image:Components/ChoiceList.py, image:Screens/OScamInfo.py |
| `ChoicelistNameSingle` | image:Components/ChoiceList.py |
| `ChoicelistSeparatorColor` | image:Components/ChoiceList.py |
| `ChoicelistUseGraphicalSeparator` | image:Components/ChoiceList.py |
| `CiModuleControlColors` | image:Components/Renderer/CiModuleControl.py |
| `ConfigListSeperator` | image:Components/ConfigList.py |
| `ConfigListSlider` | image:Components/ConfigList.py |
| `DreamexplorerIcon` | image:skin.py |
| `DreamexplorerName` | image:skin.py |
| `EPGMultiColumnScales` | image:Components/EpgListMulti.py |
| `EPGMultiColumnSpecs` | image:Components/EpgListMulti.py |
| `EPGSingleColumnScales` | image:Components/EpgListSingle.py |
| `EPGSingleColumnSpecs` | image:Components/EpgListSingle.py |
| `ExpandableListCategory` | image:skin.py |
| `ExpandableListIcon` | image:skin.py |
| `ExpandableListItem` | image:skin.py |
| `ExpandableListLock` | image:skin.py |
| `FileListIcon` | image:Components/FileList.py |
| `FileListMultiIcon` | image:Components/FileList.py |
| `FileListMultiLock` | image:Components/FileList.py |
| `FileListMultiName` | image:Components/FileList.py |
| `FileListName` | image:Components/FileList.py |
| `FrontendInfoColors` | image:Components/Addons/ServiceInfoBar.py |
| `HddStateColors` | image:Components/Converter/HddState.py |
| `MenuIconSize` | image:Screens/Menu.py |
| `MovieSelectionTitleSeparatorChar` | image:Screens/MovieSelection.py |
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
| `PluginBrowserDescr` | image:Components/PluginList.py |
| `PluginBrowserDownloadDescr` | image:Components/PluginList.py |
| `PluginBrowserDownloadIcon` | image:Components/PluginList.py |
| `PluginBrowserDownloadName` | image:Components/PluginList.py |
| `PluginBrowserIcon` | image:Components/PluginList.py |
| `PluginBrowserName` | image:Components/PluginList.py |
| `PositionerOnidTsidcolors` | image:Plugins/SystemPlugins/PositionerSetup/plugin.py |
| `RotorPositionColors` | image:Components/Converter/RotorPosition.py |
| `SatfinderExtraColors` | image:Plugins/SystemPlugins/Satfinder/plugin.py |
| `SelectionListDescr` | image:Components/SelectionList.py, image:skin.py |
| `SelectionListLock` | image:Components/SelectionList.py, image:skin.py |
| `SelectionListLockOff` | image:Components/SelectionList.py |
| `ServiceInfoAltColor` | image:Screens/ServiceInfo.py |
| `ServiceInfoLeft` | image:Screens/ServiceInfo.py |
| `ServiceInfoLeftColumnAlignment` | image:Screens/ServiceInfo.py |
| `ServiceInfoRight` | image:Screens/ServiceInfo.py |
| `ServiceInfoRightColumnAlignment` | image:Screens/ServiceInfo.py |
| `SetupIndent` | image:Screens/Satconfig.py |
| `SHOUTcastListItem` | image:skin.py |
| `VirtualKeyBoard` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardAlignment` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellBackgroundColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellBorderColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellBorderHighlightWidth` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellBorderWidth` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellEnterColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellExitColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellSelectedColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellShiftColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardCellUpperColor` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardPadding` | image:Screens/VirtualKeyBoard.py |
| `VirtualKeyBoardShiftColors` | image:Screens/VirtualKeyBoard.py |

## Font aliases read by the code (21)

`Body`, `ChoiceList`, `Dreamexplorer`, `ExpandableList`, `FileList`, `FileListMulti`, `ImsSelectionList`, `PartnerBoxBouquetList0`, `PartnerBoxBouquetList1`, `PartnerBoxChannelEPGList0`, `PartnerBoxChannelList0`, `PartnerBoxChannelList1`, `PartnerBoxE2TimerMenu0`, `PartnerBoxE2TimerMenu1`, `PartnerBoxEntryList0`, `PartnerBoxEntryList1`, `PlayList`, `PluginBrowser0`, `PluginBrowser1`, `SelectionList`, `VirtualKeyBoard`

## Colors

- Built-in names: 
- Window style colors: Background, LabelForeground, ListboxBackground, ListboxForeground, ListboxMarkedAndSelectedBackground, ListboxMarkedAndSelectedForeground, ListboxMarkedBackground, ListboxMarkedForeground, ListboxSelectedBackground, ListboxSelectedBorder, ListboxSelectedForeground, WindowTitleBackground, WindowTitleForeground
- Converted window style names: {}
- Named gradients in <colors>: no
- User overlay: skin_user_%s.xml
- Native color schemes: SkinConfig: <skin>/Layouts/Colors/*.xml (+ Layouts/Screens/<group>/*.xml with .png preview)
- Color parameters: ChoicelistSeparatorColor, CiModuleControlColors, FrontendInfoColors, HddStateColors, PositionerOnidTsidcolors, RotorPositionColors, SatfinderExtraColors, ServiceInfoAltColor, VirtualKeyBoardCellBackgroundColor, VirtualKeyBoardCellBorderColor, VirtualKeyBoardCellEnterColor, VirtualKeyBoardCellExitColor, VirtualKeyBoardCellSelectedColor, VirtualKeyBoardCellShiftColor, VirtualKeyBoardCellUpperColor, VirtualKeyBoardShiftColors
- Screens with color buttons: 211, widget types: {'StaticText': 414, 'Button': 146, 'Label': 112}

## Attributes read by Python widgets (191)

`actionButtonsPos`, `alignment`, `allVisible`, `alphaBlend`, `audioChannelsIconPath`, `audioCodecIconPath`, `autoresizeMode`, `autoresizeWidth`, `backgroundColor`, `backgroundColors`, `backgroundColorSelected`, `baseResolution`, `borderColor`, `borderWidth`, `bubbletextBackgroundColor`, `bubbletextFont`, `bubbletextPadding`, `buttonCornerRadius`, `colors`, `colposition`, `currentPageStyle`, `dateWidth`, `dividechar`, `durationWidth`, `elements`, `EntryBackgroundColor`, `EntryBackgroundColorNow`, `EntryBackgroundColorNowSelected`, `EntryBackgroundColorPast`, `EntryBackgroundColorSelected`, `EntryBorderColor`, `EntryCornerRadius`, `EntryForegroundColor`, `EntryForegroundColorNow`, `EntryForegroundColorNowSelected`, `EntryForegroundColorPast`, `EntryForegroundColorSelected`, `EntryGap`, `EntryProgressBackgroundColor`, `EntryProgressBackgroundColorSelected`, `EntryProgressColor`, `EntryProgressColorSelected`, `EntryProgressHeight`, `EntryTimeForegroundColor`, `EntryTimeForegroundColorSelected`, `EventBorderWidth`, `EventFont`, `EventFontMulti`, `EventFontSingle`, `EventNamePadding`, `EventTextSidesMargin`, `extendDirection`, `fieldMargins`, `font`, `foregroundColor`, `foregroundColors`, `foregroundColorSelected`, `fullBorder`, `halign`, `hColor`, `hidePip`, `iconMargin`, `iconSize`, `iconsWidth`, `itemHeight`, `itemHeightTwoLine`, `itemWidth`, `keepdivchar`, `labelColor`, `layoutStyle`, `linesize`, `linewidth`, `markerLine`, `markerLineColor`, `markerTextAlignment`, `maxPages`, `maxWidth`, `mColor`, `minWidth`, `noLabel`, `noWrap`, `NumberOfItems`, `NumberOfRows`, `numOfSpaces`, `offset`, `options`, `orientation`, `paddingFactor`, `partIconeShift`, `path`, `pathFont`, `pathForegroundColor`, `pbarColour`, `pbarColourPlayRec`, `pbarColourRec`, `pbarColourSeen`, `pbarHeight`, `pbarLargeWidth`, `pbarShift`, `permanent`, `picD`, `picL`, `picPage`, `picPageCurrent`, `picR`, `picServiceEventProgressbar`, `picU`, `pixmap`, `pixmaps`, `pixmapsDisabled`, `positionheight`, `positionwidth`, `progressBarWidth`, `progressPercentWidth`, `RecordBackgroundColor`, `RecordBackgroundColorSelected`, `RecordForegroundColor`, `RecordForegroundColorSelected`, `renderType`, `resolution`, `rowSplit`, `satPosLeft`, `sColor`, `scrollbarBackgroundColor`, `scrollbarBackgroundPicture`, `scrollbarbackgroundPixmap`, `scrollbarMode`, `scrollbarSliderBorderWidth`, `scrollbarSliderPicture`, `scrollbarWidth`, `selectionFrame`, `selectionListDescr`, `separatorLineColor`, `separatorLineSize`, `separatorLineThickness`, `sepLineColor`, `sepLinePixmap`, `sepLineThickness`, `ServiceBackgroundColor`, `ServiceBackgroundColorNow`, `ServiceBorderColor`, `ServiceBorderWidth`, `serviceEventSeparator`, `ServiceForegroundColor`, `ServiceForegroundColorNow`, `serviceInfoFont`, `serviceItemHeight`, `serviceNameFont`, `ServiceNamePadding`, `serviceNumberFont`, `ServiceNumberPadding`, `serviceRemainingInfoFont`, `setEventNameFont`, `setFont`, `setServiceNameFont`, `shadowColor`, `shadowOffset`, `showIcons`, `sidesMargin`, `size`, `sliderPixmap`, `small`, `spaceIconeText`, `spaceLeft`, `spaceRight`, `spacing`, `spacingAction`, `spacingActionColorGroups`, `spacingColor`, `spacingColorTight`, `spacingPixmapText`, `split`, `textBackColor`, `textColors`, `textSeparator`, `textValign`, `timeColor`, `TimelineFlat`, `TimelineFont`, `titleFont`, `titleForegroundColor`, `titleSingleFont`, `transparent`, `valign`, `videoCodecIconPath`, `warningWrongSkinParameter`, `ZapBackgroundColor`, `ZapBackgroundColorSelected`, `ZapForegroundColor`, `ZapForegroundColorSelected`, `zPosition`

## Renderer

| Renderer | GUI widget | Own attributes |
|---|---|---|
| AnalogClockLCD | eCanvas | hColor, linesize, linewidth, mColor, positionheight, positionwidth, sColor |
| AudioIcon | ePixmap | path, size |
| Canvas | eCanvas |  |
| ChannelNumber | eLabel |  |
| CiModuleControl | eLabel | allVisible |
| FixedLabel | eLabel |  |
| FrontpanelLed |  |  |
| GaugeRender | eGauge |  |
| Label | eLabel |  |
| LcdPicon | ePixmap | path, size |
| Listbox | eListbox | selectionFrame |
| NextEpgInfo | eLabel | foregroundColor, labelColor, noLabel, NumberOfItems, numOfSpaces, timeColor |
| Picon | ePixmap | path |
| PiconBg | ePixmap |  |
| Pig | eVideoWidget | hidePip |
| Pixmap | ePixmap |  |
| PositionGauge | ePositionGauge |  |
| Progress | eSlider |  |
| RatingIcon | ePixmap | small |
| RatingIconLabel | eLabel | colors, extendDirection, sidesMargin |
| Renderer |  |  |
| RollerCharLCD | eLabel |  |
| RollerCharLCDLong | eLabel |  |
| RunningText | eWidget | backgroundColor, borderColor, borderWidth, font, foregroundColor, halign, noWrap, options, shadowColor, shadowOffset, transparent, valign |
| VideoSize | eLabel |  |
| VolumeText | eLabel |  |

## Converter

| Converter | Recognized arguments |
|---|---|
| AnalogClock | Hours, Minutes, Seconds |
| AnalogClock2 | Hours, Minutes, Seconds |
| BitrateInfo | Audio, AudioValue, Video, VideoValue |
| ChannelNumbers | Australia, DVB-T, Europe |
| ClientsStreaming | ALL, ENCODER, INFO, INFO_RESOLVE, INFO_RESOLVE_SHORT, NAME, NUMBER, REF, SHORT_ALL |
| ClockToText | AsLength, AsLengthHours, AsLengthSeconds, Date, Default, Display, DisplayDate, DisplayDayDate, DisplayTime, Full, FullDate, InMinutes, LongDate, LongFullDate, Mixed, ShortDate, ShortFullDate, Timestamp, VFD, VFD08, VFD11, VFD12, VFD14, VFD18, WithSeconds |
| Combine |  |
| ConditionalShowHide | Blink, Invert |
| ConfigEntryTest | CheckInvertSourceBoolean, CheckSourceBoolean, config., Ignore, Invert |
| ConfigEntryTestVisible | CheckInvertSourceBoolean, CheckSourceBoolean, config., Ignore, Invert |
| Converter |  |
| ConverterRotator |  |
| ConverterTimeHelpers |  |
| CpuUsage |  |
| CryptoInfo | FullInfo, VerboseInfo |
| EventName | Description, DURATION, ENDTIME, ExtendedDescription, FullDescription, Genre, GenreList, IsRunningStatus, NAME, Name, NameNext, NameNextOnly, NameNow, NextDescription, NextName, NextNameOnly, NotSeparated, NotTrimmed, NowName, Pdc, PdcTime, PdcTimeShort, Rating, RatingCountry, RatingIcon, RatingTextAndColor, RawRating, Separated, SeparatorComma, SeparatorSlash, ShortDescription, SmallRating, STARTTIME, ThirdDescription, ThirdName, ThirdNameOnly, TIMERANGE, Trimmed |
| EventTime | Duration, Elapsed, EndTime, NextDuration, NextEndTime, NextStartTime, NextTimes, Progress, Remaining, StartTime, ThirdDuration, ThirdEndTime, ThirdStartTime, ThirdTimes, Times, VFDElapsed, VFDRemaining |
| FrontendInfo | AGC, ATSC, BER, DVB-C, DVB-S, DVB-T, NUMBER, SNR, SNRdB, TYPE, USE_TUNERS_STRING |
| HddState | allvisible, external, internalall, internalhdd, internalssd, nolettername |
| LayoutInfo | Full, HddInfo, HddTemp, LoadAvg, MemFree, MemTotal, Short, SwapFree, SwapTotal, UsbInfo |
| MenuEntryCompare |  |
| MovieInfo | DURATION, FILESIZE, FileSize, FullDescription, MetaDescription, Name, NotSeparated, NotTrimmed, RecordServiceName, RecordServiceRef, Separated, ShortDescription, TIMECREATED, Trimmed |
| MovieReference |  |
| PliExtraInfo | All, CryptoBeta, CryptoBiss, CryptoCaidBetaAvailable, CryptoCaidBetaSelected, CryptoCaidBissAvailable, CryptoCaidBissSelected, CryptoCaidBulCrypt1Available, CryptoCaidBulCrypt1Selected, CryptoCaidBulCrypt2Available, CryptoCaidBulCrypt2Selected, CryptoCaidConaxAvailable, CryptoCaidConaxSelected, CryptoCaidCryptoWAvailable, CryptoCaidCryptoWSelected, CryptoCaidDre3Available, CryptoCaidDre3Selected, CryptoCaidDreAvailable, CryptoCaidDreSelected, CryptoCaidIrdetoAvailable, CryptoCaidIrdetoSelected, CryptoCaidNagraAvailable, CryptoCaidNagraSelected, CryptoCaidNDSAvailable, CryptoCaidNDSSelected, CryptoCaidPowerVUAvailable, CryptoCaidPowerVUSelected, CryptoCaidSecaAvailable, CryptoCaidSecaSelected, CryptoCaidTandbergAvailable, CryptoCaidTandbergSelected, CryptoCaidViaAvailable, CryptoCaidViaSelected, CryptoConax, CryptoCryptoW, CryptoDre, CryptoInfo, CryptoIrdeto, CryptoNagra, CryptoNDS, CryptoPowerVU, CryptoSeca, CryptoTandberg, CryptoVia, DVB-T, OrbitalPosition, OrbitalPositionOrTunerSystem, PIDInfo, ResolutionString, ServiceInfo, ServiceRef, TerrestrialChannelNumber, TransponderFEC, TransponderFrequency, TransponderFrequencyMHz, TransponderInfo, TransponderInfo2line, TransponderInfoMisPls, TransponderModulation, TransponderPolarization, TransponderSymbolRate, TunerSystem, TunerType, User, VideoCodec |
| Poll |  |
| ProgressToText | InPercent |
| RdsInfo | RadioText, RasInteractiveAvailable, RtpText |
| RemainingToText | InMinutes, InSeconds, MinutesSeconds, NoSeconds, OnlyMinutes, Percentage, VFD, WithSeconds |
| RotorPosition |  |
| SensorToText |  |
| ServiceInfo | AspectIcon, ATSC, AudioChannels, AudioChannelsIcon, AudioCodec, AudioCodecChannels, AudioCodecIcon, AudioPid, AudioTracksAvailable, CABLE, CryptoIcon, DVB-C, DVB-S, DVB-T, Editmode, EEEE0000, FFFF0000, Framerate, Freq_Info, frequency, HasHBBTV, HasTelext, Is1080, Is480, Is4K, Is576, Is720, IsATSC, IsCrypted, IsDvbC, IsDvbS, IsDvbS2, IsDvbS2X, IsDvbT, IsDvbT2, IsHD, IsHDR, IsHDR10, IsHLG, IsMultichannel, IsNotWidescreen, IsSD, IsSDAndNotWidescreen, IsSDAndWidescreen, IsSDR, IsSoftCSA, IsStereo, IsStream, IsStreamRelay, IsVideoAVC, IsVideoHEVC, IsVideoMPEG2, IsWidescreen, localhost, OnId, orbital_position, PcrPid, PmtPid, Progressive, S2X, SAT, Sid, SubservicesAvailable, SubtitlesAvailable, SubtitlesIcon, TeletextIcon, TERR, TransferBPS, TsId, TxtPid, VideoCodecIcon, VideoGammaIcon, VideoHeight, VideoInfo, VideoPid, VideoResolutionIcon, VideoWidth |
| ServiceName | EditReference, Name, NAME, NameAndEvent, NameOnly, NUMBER, ORBPOS, Provider, PROVIDER, Reference, StreamUrl, TUNERSYSTEM |
| ServiceName2 | AllRef, Bouquet, DVB-C, DVB-S, DVB-T, FROM BOUQUET, FROM PROVIDERS, FROM SATELLITES, IP-TV, Iptv, Name, Number, OrbitalPos, Provider, Reference, Satellit, Satellite, TransponderInfo |
| ServiceOrbitalPosition | Short |
| ServicePosition | Detailed, Gauge, InMinutes, Length, MinutesSeconds, Negate, NoSeconds, OnlyMinutes, Percentage, Position, Remaining, ShowHours, ShowNoSeconds, Summary, WithSeconds |
| ServiceTime | Duration, EndTime, StartTime |
| StaticMultiList |  |
| StaticText |  |
| StreamInfo | StreamType, StreamUrl |
| Streaming |  |
| Streaming2 | default_audio_pid |
| StringList |  |
| StringListSelection |  |
| TemplatedMultiContent | grid, horizontal, orGrid, orHorizontal, orVertical, vertical |
| TemplatedMultiContentEx | default, fonts, itemHeight, orGrid, orHorizontal, orVertical, template, templates |
| TextCase | ToLower, ToUpper |
| TransponderInfo | ATSC, detailed_satpos, DVB-C, DVB-T |
| TunerInfo | TunerAvailable, TunerUseMask |
| VAudioInfo | AudioCodec, AudioIcon, dolbydigital, dolbydigitalplus, dolbytruehd, wma |
| VNetSpeedInfo | DRO_RCL, DRO_RCW, DRO_TML, DRO_TMW, ERR_RCL, ERR_RCW, ERR_TML, ERR_TMW, NET_TYP, RC_MB, RCL, RCL_MB, RCLT, RCT, RCW, RCW_MB, RCWT, TM_MB, TML, TML_MB, TMLT, TMT, TMW, TMW_MB, TMWT |
| ValueBitTest |  |
| ValueRange |  |
| ValueToPixmap | LanguageCode, Path |
| VfdDisplay | clock, loop, noblink, nozero, number |
| genre |  |

## Screens

| Class | Skin names looked up | Widgets | Plugin |
|---|---|---|---|
| About | About, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_menu (StaticText), key_red (Button), key_yellow (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| AboutBase | AboutOE, AboutBase, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| AboutBoxInfo | AboutBoxInfo, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| AboutSoftwareVersions | AboutSoftwareVersions, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| AboutSummary | AboutSummary, ScreenSummary | AboutText (StaticText), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| AboutUserInstalledPlugins | AboutUserInstalledPlugins, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| AdapterSetup | AdapterSetup | Adapter (StaticText), Adaptertext (StaticText), DNS1 (StaticText), DNS1text (StaticText), DNS2 (StaticText), DNS2text (StaticText), Gateway (StaticText), Gatewaytext (StaticText), HelpWindow (Pixmap), IP (StaticText), IPtext (StaticText), Image (Pixmap), Mask (StaticText), Netmasktext (StaticText), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), introduction2 (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| AdapterSetupConfiguration | AdapterSetupConfiguration | IF (StaticText), IFtext (StaticText), Image (Pixmap), ScreenPath (StaticText), Statustext (StaticText), Title (StaticText), description (StaticText), devicepic (MultiPixmap), key_help (StaticText), key_red (StaticText), menulist (MenuList), statuspic (MultiPixmap), title (StaticText) |  |
| AudioSelection | AudioSelection | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), streams (List), title (StaticText) |  |
| AutoDiseqc | AutoDiseqc | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), statusbar (StaticText), title (StaticText), tunerstatusbar (StaticText) |  |
| BouquetSelectionBox | BouquetSelectionBox, Setup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (SelectionList), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| BouquetSelectionBoxSummary | SetupSummary, BouquetSelectionBoxSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), SetupEntry (StaticText), SetupTitle (StaticText), SetupValue (StaticText), Title (StaticText), title (StaticText) |  |
| BouquetSelector | BouquetSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (MenuList), title (StaticText) |  |
| BufferIndicator | BufferIndicator | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), status (Label), title (StaticText) |  |
| ButtonSetup | ButtonSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), choosen (ChoiceList), description (Label), list (ChoiceList), title (StaticText) |  |
| ButtonSetupSelect | ButtonSetupSelect | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), choosen (ChoiceList), description (Label), key_green (Button), key_red (Button), list (ChoiceList), title (StaticText) |  |
| CCcamInfoConfigMenu | CCcamInfoConfigMenu | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| CCcamInfoConfigSwitcher | CCcamInfoConfigSwitcher | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list (CCcamConfigList), title (StaticText) |  |
| CCcamInfoEcmInfoSelection | CCcamInfoEcmInfoSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), list (MenuList), title (StaticText) |  |
| CCcamInfoInfoScreen | CCcamInfoInfoScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Label), text (ScrollLabel), title (StaticText) |  |
| CCcamInfoMain | CCcamInfoMain | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (CCcamList), title (StaticText) |  |
| CCcamInfoMenuConfig | CCcamInfoMenuConfig | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Label), key_red (Label), key_yellow (Label), list (CCcamConfigList), title (StaticText) |  |
| CCcamInfoRemoteBoxMenu | CCcamInfoRemoteBoxMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list (MenuList), title (StaticText) |  |
| CCcamInfoServerMenu | CCcamInfoServerMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), info (Label), key_red (Label), list (CCcamList), title (StaticText) |  |
| CCcamInfoShareInfo | CCcamInfoShareInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), list (CCcamShareList), title (StaticText) |  |
| CCcamInfoSubMenu | CCcamInfoSubMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), info (Label), key_green (Label), key_red (Label), list (MenuList), title (StaticText) |  |
| CCcamShareViewMenu | CCcamShareViewMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), cards (Label), key_help (StaticText), key_red (Label), list (CCcamShareViewList), providers (Label), reshare (Label), title (Label), uphops (Label) |  |
| ChannelContextMenu | ChannelContextMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (ChoiceList), title (StaticText) |  |
| ChannelSelection | SlimChannelSelection, SimpleChannelSelection, ChannelSelection | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (createServiceList), title (StaticText) |  |
| ChannelSelectionBase | ChannelSelectionBase | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (createServiceList), title (StaticText) |  |
| ChannelSelectionRadio | ChannelSelectionRadio | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (createServiceList), title (StaticText) |  |
| ChapterZap | ChapterZap | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), chapter (Label), number (Label), title (StaticText) |  |
| ChkrootInit | Setup, ChkrootInit | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_green (StaticText), key_red (StaticText), title (StaticText) |  |
| ChoiceBox | ChoiceBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), list (ChoiceList), summary_list (StaticText), summary_selection (StaticText), text (Label), title (StaticText) |  |
| CiSelection | CiSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), text (Label), title (StaticText) |  |
| ClientModeScreen | ClientModeScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| CommitInfo | CommitInfo, AboutOE | AboutScrollLabel (ScrollLabel), HintText (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_left (StaticText), key_menu (StaticText), key_red (StaticText), key_right (StaticText), title (StaticText) |  |
| CommitInfoSetup | CommitInfoSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| CommitInfoSummary | CommitInfoSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), commitText (StaticText), title (StaticText) |  |
| ConfFileSetup | ConfFileSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| Console | Console | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (ScrollLabel), title (StaticText) |  |
| CronTimers | CronTimers | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), footnote (Label), key (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labdisabled (Label), labrun (Label), labstop (Label), list (List), title (StaticText) |  |
| CronTimersConfig | CronTimersConfig, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| Devices | Devices, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| Dish | Dish | Dishpixmap (BlinkingPixmapConditional), From (Label), Goto (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), Tuner (Label), posFrom (Label), posGoto (Label), title (StaticText), tunerName (Label), turnSpeed (Label), turnTime (Label) |  |
| Dishpip | Dishpip | Dishpixmap (Boolean), From (Label), Frontend (FrontendStatus), Goto (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), Tuner (Label), posFrom (Label), posGoto (Label), title (StaticText), tunerName (Label), turnSpeed (Label), turnTime (Label) |  |
| dummyScreen | dummyScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| DVDOverlay | DVDOverlay | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| DVDPlayer | DVDPlayer | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), angleLabel (Label), anglePix (Pixmap), audioLabel (Label), chapterLabel (Label), key_help (StaticText), subtitleLabel (Label), title (StaticText) |  |
| DVDSummary | DVDSummary, ScreenSummary | Chapter (Label), Image (Pixmap), ScreenPath (StaticText), Time (Label), Title (Label), title (StaticText) |  |
| EpgBouquetSelector | BouquetSelector, EpgBouquetSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (MenuList), title (StaticText) |  |
| EpgDeleteMsg | MessageBox, EpgDeleteMsg, MessageBoxSimple, MessageBoxWizard | Image (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), icon (MultiPixmap), key_help (StaticText), list (MenuList), rc (MultiPixmap), selectedChoice (StaticText), text (Label), title (StaticText) |  |
| EpgLoadMsg | MessageBox, EpgLoadMsg, MessageBoxSimple, MessageBoxWizard | Image (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), icon (MultiPixmap), key_help (StaticText), list (MenuList), rc (MultiPixmap), selectedChoice (StaticText), text (Label), title (StaticText) |  |
| EpgSaveMsg | MessageBox, EpgSaveMsg, MessageBoxSimple, MessageBoxWizard | Image (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), icon (MultiPixmap), key_help (StaticText), list (MenuList), rc (MultiPixmap), selectedChoice (StaticText), text (Label), title (StaticText) |  |
| EPGSelection | EPGSelection, SingleEPG | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (EPGListSingle), title (StaticText) |  |
| EPGSelectionBase | EPGSelectionBase | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), title (StaticText) |  |
| EPGSelectionChannel | SingleEPG, EPGSelection, EPGSelectionChannel | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (EPGListSingle), title (StaticText) |  |
| EPGSelectionGrid | GridEPG, GraphicalEPG, GridEPGPIG, GraphicalEPGPIG, EPGSelectionGrid | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), bouquetlist (EPGBouquetList), change_bouquet (Label), jump (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), lab1 (Label), list (EPGListGrid), page (Label), primetime (Label), timeline_now (Pixmap), timeline_text (TimelineText), title (StaticText) |  |
| EPGSelectionInfobarGrid | InfoBarGridEPG, GraphicalInfoBarEPG, EPGSelectionInfobarGrid, GridEPG, GraphicalEPG, GridEPGPIG, GraphicalEPGPIG | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), bouquetlist (EPGBouquetList), change_bouquet (Label), jump (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), lab1 (Label), list (EPGListGrid), page (Label), primetime (Label), timeline_now (Pixmap), timeline_text (TimelineText), title (StaticText) |  |
| EPGSelectionInfobarSingle | InfobarSingleEPG, QuickEPG, EPGSelectionInfobarSingle | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), bouquetlist (EPGBouquetList), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (EPGListSingle), title (StaticText) |  |
| EPGSelectionMulti | MultiEPG, EPGSelectionMulti | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), bouquetlist (EPGBouquetList), date (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), lab1 (Label), list (EPGListMulti), more_button (Pixmap), more_button_sel (Pixmap), more_text (Label), next_button (Pixmap), next_button_sel (Pixmap), next_text (Label), now_button (Pixmap), now_button_sel (Pixmap), now_text (Label), title (StaticText) |  |
| EPGSelectionSimilar | EPGSelectionSimilar, SingleEPG, EPGSelection | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (EPGListSingle), title (StaticText) |  |
| EPGSelectionSingle | SingleEPG, EPGSelection, EPGSelectionSingle | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), bouquetlist (EPGBouquetList), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_play (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (EPGListSingle), title (StaticText) |  |
| EPGServiceNumberSelectionPopup | EPGServiceNumberSelection, EPGServiceNumberSelectionPopup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), number (Label), service (ServiceEvent), title (StaticText) |  |
| EventViewContextMenu | EventViewContextMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), menu (MenuList), title (StaticText) |  |
| EventViewEPGSelect | EventView, EventViewEPGSelect | Event (Event), FullDescription (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), blue (Pixmap), channel (Label), datetime (Label), duration (Label), epg_description (ScrollLabel), epg_eventname (ScrollLabel), green (Pixmap), key_blue (Button), key_green (Button), key_menu (StaticText), key_red (Button), key_yellow (Button), red (Pixmap), summary_description (StaticText), title (StaticText), yellow (Pixmap) |  |
| EventViewSimple | EventView, EventViewSimple | Event (Event), FullDescription (ScrollLabel), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), channel (Label), datetime (Label), duration (Label), epg_description (ScrollLabel), epg_eventname (ScrollLabel), key_menu (StaticText), key_red (Button), summary_description (StaticText), title (StaticText) |  |
| ExtensionsList | ExtensionsList, ChoiceBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), list (ChoiceList), summary_list (StaticText), summary_selection (StaticText), text (Label), title (StaticText) |  |
| FactoryReset | FactoryReset, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| FallbackTunerSetup | FallbackTunerSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| FixedMenu | FixedMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (List), title (StaticText) |  |
| Globals | Globals | CurrentTime (Clock), Image (Pixmap), OnlineStableUpdateState (OnlineUpdateStableCheck), OnlineUnstableUpdateState (OnlineUpdateUnstableCheck), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| HarddiskFsckSelection | HarddiskSelection, HarddiskFsckSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), title (StaticText) |  |
| HarddiskSelection | HarddiskSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), title (StaticText) |  |
| HarddiskSetup | HarddiskSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), bus (Label), capacity (Label), key_green (Label), key_red (Label), model (Label), title (StaticText) |  |
| HelpMenu | HelpMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (HelpMenuList), longshift_key0 (Label), longshift_key1 (Label), rc (MultiPixmap), title (StaticText) |  |
| HideVBILine | HideVBILine | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| HistoryZapSelector | HistoryZapSelector | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_help (StaticText), menu (List), title (StaticText) |  |
| InfoBar | InfoBar | ExtensionsAvailable (Boolean), Image (Pixmap), RecordingPossible (Boolean), ScreenPath (StaticText), ShowAudioOnYellow (Boolean), ShowRecordOnRed (Boolean), ShowTimeshiftOnYellow (Boolean), Title (StaticText), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), title (StaticText) |  |
| InfoBarMoviePlayerSummary | InfoBarMoviePlayerSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), speed_summary (StaticText), state_summary (StaticText), statusicon_summary (MultiPixmap), title (StaticText) |  |
| InfoBarSummary | InfoBarSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| InputBox | InputBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), input (Input), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_text (StaticText), text (Label), title (StaticText) |  |
| InputDeviceSelection | InputDeviceSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), list (List), title (StaticText) |  |
| InputDeviceSetup | InputDeviceSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| InsertService | InsertService, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| InstallWizard | InstallWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| InstallWizardIpkgUpdater | InstallWizardIpkgUpdater | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), statusbar (StaticText), title (StaticText) |  |
| Ipkg | Ipkg | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| JobView | JobView | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), job_name (StaticText), job_progress (Progress), job_status (StaticText), job_task (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), summary_job_name (StaticText), summary_job_progress (Progress), summary_job_task (StaticText), title (StaticText) |  |
| LanguageDownloadBrowser | LanguageDownloadBrowser, PluginDownloadBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), list (PluginList), text (Label), title (StaticText) |  |
| LanguageSelection | LanguageSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), languages (List), title (StaticText) |  |
| LanguageSelectionSummary | LanguageSelectionSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), flag (Pixmap), summarylangsel (StaticText), title (StaticText) |  |
| LanguageWizard | LanguageWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), languages (List), rc (MultiPixmap), summarytext (StaticText), text (Label), title (StaticText), wizard (Pixmap) |  |
| LanguageWizardSummary | LanguageWizardSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| LcdSkinSelector | LcdSkinSelector, SkinSelector, __SkinSelector__ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), preview (Pixmap), skins (List), title (StaticText) |  |
| LocationBox | LocationBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (Button), key_green (Button), key_help (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), red (Pixmap), target (Label), text (Label), textbook (Label), title (StaticText), yellow (Pixmap) |  |
| LogBase | NetworkInadynLog, LogBase, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| LogManager | LogManager | Image (Pixmap), LogsSize (LogInfo), ScreenPath (StaticText), Title (StaticText), key_green (Button), key_red (Button), key_yellow (Button), list (MultiFileSelectList), title (StaticText) |  |
| LogManagerFb | LogManagerFb | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), list (FileList), red (Label), title (StaticText), yellow (Label) |  |
| LogManagerViewLog | LogManagerViewLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_red (Button), key_yellow (Button), list (MenuList), title (StaticText) |  |
| MainMenu | MainMenu, Menu, _, menu_ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_blue (StaticText), key_help (StaticText), menu (List), title (StaticText) |  |
| Menu | Menu, _, menu_ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_blue (StaticText), key_help (StaticText), menu (List), title (StaticText) |  |
| MenuSort | MenuSort, Menu, _, menu_ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_next (StaticText), key_previous (StaticText), key_red (StaticText), key_yellow (StaticText), menu (List), title (StaticText) |  |
| MessageBox | MessageBox, MessageBoxSimple, MessageBoxWizard | Image (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), icon (MultiPixmap), key_help (StaticText), list (MenuList), rc (MultiPixmap), selectedChoice (StaticText), text (Label), title (StaticText) |  |
| MiniDLNASelection | uShareSelection, MiniDLNASelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| MinuteInput | MinuteInput | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), minutes (Input), title (StaticText) |  |
| MMIDialog | MMIDialog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), bottom (Label), entries (ConfigList), key_menu (StaticText), subtitle (Label), title (Label) |  |
| MovieBrowserConfiguration | MovieBrowserConfiguration, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| MovieContextMenu | MovieContextMenu, Setup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ChoiceList), description (StaticText), footnote (Label), key_red (StaticText), title (StaticText) |  |
| MovieContextMenuSummary | MovieContextMenuSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), selected (StaticText), title (StaticText) |  |
| MoviePlayer | MoviePlayer | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), eventname (Label), key_blue (Label), key_green (Label), key_help (StaticText), key_yellow (Label), speed (Label), state (Label), statusicon (MultiPixmap), title (StaticText) |  |
| MovieSelection | MovieSelectionSlim, MovieSelection | DescriptionBorder (Pixmap), Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), TrashcanSize (Label), chosenletter (Label), freeDiskSpace (Label), key_0 (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (MovieList), movie_off (MultiPixmap), movie_sort (MultiPixmap), title (StaticText), waitingtext (Label) |  |
| MovieSelectionSummary | MovieSelectionSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), name (StaticText), title (StaticText) |  |
| MultiBootSelector | MultiBootSelector, Setup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ChoiceList), description (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| MultiBootSelectorSummary | SetupSummary, MultiBootSelectorSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), SetupEntry (StaticText), SetupTitle (StaticText), SetupValue (StaticText), Title (StaticText), title (StaticText) |  |
| Mute | Mute | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| NameserverSetup | NameserverSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkAdapterSelection | NetworkAdapterSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (List), title (StaticText) |  |
| NetworkAdapterTest | NetworkAdapterTest | Adapter (MultiColorLabel), AdapterInfo (MultiPixmap), AdapterInfo_OK (Pixmap), AdapterInfo_Text (MultiColorLabel), Adaptertext (MultiColorLabel), DNS (MultiColorLabel), DNSInfo (MultiPixmap), DNSInfo_Check (MultiPixmap), DNSInfo_Text (MultiColorLabel), DNStext (MultiColorLabel), Dhcp (MultiColorLabel), DhcpInfo (MultiPixmap), DhcpInfo_Check (MultiPixmap), DhcpInfo_Text (MultiColorLabel), Dhcptext (MultiColorLabel), EditSettingsButton (MultiPixmap), EditSettings_Text (MultiColorLabel), IP (MultiColorLabel), IPInfo (MultiPixmap), IPInfo_Check (MultiPixmap), IPInfo_Text (MultiColorLabel), IPtext (MultiColorLabel), Image (Pixmap), InfoText (Label), InfoTextBorder (Pixmap), Network (MultiColorLabel), NetworkInfo (MultiPixmap), NetworkInfo_Check (MultiPixmap), NetworkInfo_Text (MultiColorLabel), Networktext (MultiColorLabel), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkAfp | NetworkAfp, NetworkServiceSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkFtp | NetworkFtp, NetworkServiceSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkInadyn | NetworkInadyn | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), alias (Label), autostart (Label), key_blue (Label), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (Label), labactive (Label), labalias (Label), labdisabled (Label), labpass (Label), labrun (Label), labstop (Label), labsys (Label), labtime (Label), labuser (Label), password (Label), sactive (Pixmap), sinactive (Pixmap), status (Label), system (Label), time (Label), title (StaticText), username (Label) |  |
| NetworkInadynLog | NetworkInadynLog, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| NetworkInadynSetup | NetworkInadynSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkMacSetup | NetworkMacSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkMiniDLNA | NetworkMiniDLNA | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostart (Label), dlna (Label), dlnaactive (Pixmap), dlnainactive (Pixmap), iface (Label), inotify (Label), inotifyactive (Pixmap), inotifyinactive (Pixmap), key_blue (Label), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (Label), labactive (Label), labdisabled (Label), labiface (Label), labport (Label), labrun (Label), labserialno (Label), labsharedir (Label), labstop (Label), labuser (Label), port (Label), serialno (Label), sharedir (Label), status (Label), title (StaticText), tivo (Label), tivoactive (Pixmap), tivoinactive (Pixmap), username (Label) |  |
| NetworkMiniDLNALog | NetworkMiniDLNALog, NetworkInadynLog, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| NetworkMiniDLNASetup | NetworkMiniDLNASetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkMountsMenu | NetworkMountsMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_help (StaticText), key_red (StaticText), menulist (MenuList), title (StaticText) |  |
| NetworkNfs | NetworkNfs, NetworkServiceSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkOpenvpn | NetworkOpenvpn, NetworkServiceSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkPassword | Setup, NetworkPassword | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkSamba | NetworkSamba, NetworkServiceSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkSambaLog | NetworkSambaLog, NetworkInadynLog, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| NetworkService | NetworkServiceSetup, NetworkService | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkServicesSummary | NetworkServicesSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostartstatus_summary (StaticText), status_summary (StaticText), title (StaticText) |  |
| NetworkSetupService | NetworkSetupService | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostart (Label), key_blue (Label), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (Label), labactive (Label), labdisabled (Label), labrun (Label), labstop (Label), status (Label), title (StaticText) |  |
| NetworkTelnet | NetworkTelnet, NetworkServiceSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), title (StaticText) |  |
| NetworkuShare | NetworkuShare | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostart (Label), dlna (Label), dlnaactive (Pixmap), dlnainactive (Pixmap), iface (Label), key_blue (Label), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (Label), labactive (Label), labdisabled (Label), labiface (Label), labport (Label), labrun (Label), labsharedir (Label), labstop (Label), labtelnetport (Label), labuser (Label), port (Label), sharedir (Label), status (Label), telnet (Label), telnetactive (Pixmap), telnetinactive (Pixmap), telnetport (Label), title (StaticText), username (Label), web (Label), webactive (Pixmap), webinactive (Pixmap), xbox (Label), xboxactive (Pixmap), xboxinactive (Pixmap) |  |
| NetworkuShareLog | NetworkuShareLog, NetworkInadynLog, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| NetworkuShareSetup | NetworkuShareSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NetworkVpnLog | NetworkVpnLog, NetworkInadynLog, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| NetworkWizard | NetworkWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), config (ConfigList), key_red (Label), languagetext (Label), list (List), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), title (StaticText), wizard (Pixmap) |  |
| NimSelection | NimSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_info (StaticText), key_red (StaticText), key_yellow (StaticText), nimlist (List), title (StaticText) |  |
| NimSetup | NimSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| NumberZap | NumberZapPicon, NumberZap | Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), channel (Label), channel_summary (StaticText), number (Label), number_summary (StaticText), servicename (Label), servicename_summary (StaticText), title (StaticText) |  |
| NumericalTextInputHelpDialog | NumericalTextInputHelpDialog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), help1 (Label), help2 (Label), title (StaticText) |  |
| OscamInfoConfigScreen | OscamInfoConfigScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), status (StaticText), title (StaticText) |  |
| OscamInfoMenu | OscamInfoMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), mainmenu (oscMenuList), title (StaticText) |  |
| oscECMInfo | oscECMInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), output (oscMenuList), title (StaticText) |  |
| oscEntitlements | oscEntitlements | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), output (List), title (StaticText) |  |
| oscInfo | oscInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| oscReaderStats | oscReaderStats | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), output (List), title (StaticText) |  |
| ParentalControlSetup | ParentalControlSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| PermanentPinEntry | ParentalControlChangePin, Setup, PermanentPinEntry | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| PictureInPicture | PictureInPicture | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText), video (VideoWindow) |  |
| PictureInPictureZapping | PictureInPictureZapping | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| PinInput | PinInputPopup, PinInput | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), input (Input), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_text (StaticText), service (Label), text (Label), title (StaticText), tries (Label) |  |
| PiPSetup | PiPSetup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (Label), title (StaticText) |  |
| PiPZapSelection | SlimChannelSelection, SimpleChannelSelection, ChannelSelection, PiPZapSelection | Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (createServiceList), title (StaticText) |  |
| PluginBrowser | PluginBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_0 (StaticText), key_green (Button), key_help (StaticText), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), key_red (Button), key_yellow (Button), title (StaticText) |  |
| PluginBrowserSummary | PluginBrowserSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), desc (StaticText), entry (StaticText), title (StaticText) |  |
| PluginDownloadBrowser | PluginDownloadBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), list (PluginList), text (Label), title (StaticText) |  |
| PopupChoiceBox | PopupChoiceBox, ChoiceBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), list (ChoiceList), summary_list (StaticText), summary_selection (StaticText), text (Label), title (StaticText) |  |
| PowerTimerEditList | TimerEditList, PowerTimerEditList | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_blue (Button), key_green (Button), key_info (StaticText), key_red (Button), key_yellow (Button), timerlist (PowerTimerList), title (StaticText) |  |
| PowerTimerEditListSummary | PowerTimerEditListSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), duration (StaticText), state (StaticText), time (StaticText), timertype (StaticText), title (StaticText) |  |
| PowerTimerEntry | PowerTimerEntry, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Pixmap), canceltext (Label), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Pixmap), oktext (Label), title (StaticText) |  |
| ProcessingScreen | Processing, ProcessingScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), progress (ProgressBar), title (StaticText) |  |
| PVRState | PVRState | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), eventname (Label), speed (Label), state (Label), statusicon (MultiPixmap), title (StaticText) |  |
| QuickSubtitlesConfigMenu | QuickSubtitlesConfigMenu | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText), videofps (Label) |  |
| QuitMainloopScreen | QuitMainloopScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (Label), title (StaticText) |  |
| RadioInfoBar | RadioInfoBar | Image (Pixmap), RdsDecoder (RdsDecoder), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| RassInteractive | RassInteractive | Image (Pixmap), Marker (Label), ScreenPath (StaticText), Title (StaticText), subpages_1 (Pixmap), subpages_2 (Pixmap), subpages_3 (Pixmap), subpages_4 (Pixmap), subpages_5 (Pixmap), subpages_6 (Pixmap), subpages_7 (Pixmap), subpages_8 (Pixmap), subpages_9 (Pixmap), title (StaticText) |  |
| RdsInfoDisplay | RdsInfoDisplay | Image (Pixmap), RadioText (Label), RassLogo (Pixmap), RtpText (Label), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| RdsInfoDisplaySummary | RdsInfoDisplaySummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), message (StaticText), title (StaticText) |  |
| RecordingSettings | RecordingSettings, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| RecordTimerEntry | RecordTimerEntry, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Pixmap), canceltext (Label), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Pixmap), oktext (Label), title (StaticText) |  |
| RemoteControlType | RemoteControlType, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| ScanSetup | ScanSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| ScanSimple | ScanSimple, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| Scart | Scart | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| Screensaver | Screensaver | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), picture (Pixmap), title (StaticText) |  |
| ScreenSummary | ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| SecondInfoBar | SecondInfoBarSimple, SecondInfoBar | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), channel (Label), epg_description (ScrollLabel), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), title (StaticText) |  |
| Seekbar | Seekbar | Image (Pixmap), PositionGauge (Label), ScreenPath (StaticText), Title (StaticText), cursor (MovingPixmap), time (Label), title (StaticText) |  |
| SelectSatsEntryScreen | SelectSatsEntryScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), hint (Label), key_blue (Button), key_green (Button), key_red (Button), key_yellow (Button), list (SelectionList), title (StaticText) |  |
| ServiceInfo | ServiceInfoSimple, ServiceInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), red (Label), title (StaticText), yellow (Label) |  |
| ServiceInfoSummary | ServiceInfoSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), info (StaticText), title (StaticText) |  |
| ServiceScan | ServiceScan | FrontendInfo (FrontendInfo), Image (Pixmap), ScreenPath (StaticText), Title (Label), key_green (Label), key_red (Label), network (Label), pass (Label), scan (CScan), scan_progress (ProgressBar), scan_state (Label), servicelist (FIFOList), title (StaticText), transponder (Label) |  |
| ServiceScanSummary | ServiceScanSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Service (Label), Title (Label), scan_progress (ProgressBar), title (StaticText) |  |
| SessionGlobals | SessionGlobals | CurrentService (CurrentService), Event_Next (EventInfo), Event_Now (EventInfo), FrontendInfo (FrontendInfo), FrontendStatus (FrontendStatus), Image (Pixmap), RecordState (RecordState), ScreenPath (StaticText), Standby (Boolean), Title (StaticText), TunerInfo (TunerInfo), VideoPicture (Source), title (StaticText) |  |
| Setup | Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| SetupSummary | SetupSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), SetupEntry (StaticText), SetupTitle (StaticText), SetupValue (StaticText), Title (StaticText), entry (StaticText), title (StaticText), value (StaticText) |  |
| SimpleChannelSelection | SimpleChannelSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), list (createServiceList), title (StaticText) |  |
| SkinSelector | SkinSelector, __SkinSelector__ | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), preview (Pixmap), skins (List), title (StaticText) |  |
| SkinSelectorSummary | SkinSelectorSummary, ScreenSummary | Image (Pixmap), Name (StaticText), ScreenPath (StaticText), Title (StaticText), entry (StaticText), title (StaticText), value (StaticText) |  |
| SoftcamScript | SoftcamScript, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), info (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| SoftwareUpdateChanges | SoftwareUpdateChanges, CommitInfo, AboutOE | AboutScrollLabel (ScrollLabel), HintText (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_left (StaticText), key_menu (StaticText), key_red (StaticText), key_right (StaticText), title (StaticText) |  |
| Standby | Standby | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| Standby2 | Standby, Standby2 | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| StandbySummary | StandbySummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| StartWizard | StartWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ConfigList), languagetext (Label), list (List), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), title (StaticText), wizard (Pixmap) |  |
| StreamingClientsInfo | StreamingClientsInfo, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| StreamRelaySetup | StreamRelaySetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| SubservicesQuickzap | SubservicesQuickzap | CurrentSubserviceNumber (Label), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) |  |
| SubtitleDisplay | SubtitleDisplay | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), subtitles (Label), title (StaticText) |  |
| SubtitleSelection | AudioSelection, SubtitleSelection | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), streams (List), title (StaticText) |  |
| SystemMemoryInfo | SystemMemoryInfo, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| SystemNetworkInfo | SystemNetworkInfo, WlanStatus, AboutOE, TextBox | BSSID (StaticText), ESSID (StaticText), IF (StaticText), IFtext (StaticText), Image (Pixmap), LabelBSSID (StaticText), LabelBitrate (StaticText), LabelESSID (StaticText), LabelEnc (StaticText), LabelQuality (StaticText), LabelSignal (StaticText), ScreenPath (StaticText), Statustext (StaticText), Title (StaticText), bitrate (StaticText), devicepic (MultiPixmap), enc (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), quality (StaticText), signal (StaticText), statuspic (MultiPixmap), title (StaticText) |  |
| SystemSwapsInfo | SystemSwapsInfo, AboutOE, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), lab1 (StaticText), lab2 (StaticText), lab3 (StaticText), title (StaticText) |  |
| TextBox | TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) |  |
| Time | Time, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| TimeDateInput | TimeDateInput, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| TimerEditList | TimerEditList | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), key_blue (StaticText), key_green (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), timerlist (TimerList), title (StaticText) |  |
| TimerEditListSummary | TimerEditListSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), duration (StaticText), name (StaticText), service (StaticText), state (StaticText), time (StaticText), title (StaticText) |  |
| TimerEntry | TimerEntry, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Pixmap), canceltext (Label), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Pixmap), oktext (Label), title (StaticText) |  |
| TimerEntry | TimerEntry, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Pixmap), canceltext (Label), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Pixmap), oktext (Label), title (StaticText) |  |
| TimerEntryBase | TimerEntryBase, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Pixmap), canceltext (Label), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Pixmap), oktext (Label), title (StaticText) |  |
| TimerLog | TimerLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_help (StaticText), key_red (Button), logentry (Label), loglist (MenuList), title (StaticText) |  |
| TimerLog | TimerLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_help (StaticText), key_red (Button), logentry (Label), loglist (MenuList), title (StaticText) |  |
| TimerLogBase | TimerLogBase | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_help (StaticText), key_red (Button), logentry (Label), loglist (MenuList), title (StaticText) |  |
| TimerSanityConflict | TimerSanityConflict | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_red (StaticText), key_yellow (StaticText), list (MenuList), timer1 (TimerList), timer2 (TimerList), title (StaticText) |  |
| TimerSelection | TimerSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), timerlist (TimerList), title (StaticText) |  |
| TimeshiftLocationBox | LocationBox, TimeshiftLocationBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (Button), key_green (Button), key_help (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), red (Pixmap), target (Label), text (Label), textbook (Label), title (StaticText), yellow (Pixmap) |  |
| TimeshiftSettings | TimeshiftSettings, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| TimeshiftState | TimeshiftState | Image (Pixmap), PTSSeekBack (Pixmap), PTSSeekPointer (Pixmap), ScreenPath (StaticText), Title (StaticText), eventname (Label), speed (Label), state (Label), statusicon (MultiPixmap), title (StaticText) |  |
| TranslationInfo | TranslationInfo | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), TranslationInfo (StaticText), TranslatorName (StaticText), key_red (Button), title (StaticText) |  |
| TryQuitMainloop | MessageBoxSimple, TryQuitMainloop, MessageBox, MessageBoxWizard | Image (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), icon (MultiPixmap), key_help (StaticText), list (MenuList), rc (MultiPixmap), selectedChoice (StaticText), text (Label), title (StaticText) |  |
| UBISlotManager | UBISlotManager, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| UnhandledKey | UnhandledKey | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), UnhandledKeyPixmap (Pixmap), title (StaticText) |  |
| UpdateChoices | UpdateChoices, ChoiceBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), description (Label), feedStatusMSG (Label), key_help (StaticText), key_menu (StaticText), key_next (StaticText), key_previous (StaticText), list (ChoiceList), summary_list (StaticText), summary_selection (StaticText), text (Label), title (StaticText), tl_green (Pixmap), tl_off (Pixmap), tl_red (Pixmap), tl_yellow (Pixmap) |  |
| UpdatePlugin | UpdatePlugin | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), feedStatusMSG (Label), title (StaticText), tl_green (Pixmap), tl_off (Pixmap), tl_red (Pixmap), tl_yellow (Pixmap) |  |
| UserInterfacePositioner | UserInterfacePositioner | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), status (StaticText), title (StaticText) |  |
| UserInterfacePositionerWizard | UserInterfacePositionerWizard, StartWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), config (ConfigList), languagetext (Label), list (List), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), title (StaticText), wizard (Pixmap) |  |
| uShareSelection | uShareSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| VideoMode | VideoMode | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText), videomode (Label) |  |
| VideoSetup | VideoSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) |  |
| VideoWizard | VideoWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ConfigList), languagetext (Label), list (List), portpic (Pixmap), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), title (StaticText), wizard (Pixmap) |  |
| VideoWizardSummary | VideoWizardSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (StaticText), title (StaticText) |  |
| VirtualKeyBoard | VirtualKeyBoard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_red (StaticText), key_text (StaticText), key_yellow (StaticText), language (Label), list (VirtualKeyBoardList), locale (Label), mode (Label), prompt (Label), text (Input), title (StaticText) |  |
| VirtualKeyBoardSummary | VirtualKeyBoardSummary, PluginBrowserSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), entry (StaticText), title (StaticText) |  |
| Volume | Volume | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VolumeText (Label), title (StaticText) |  |
| VuWizard | VuWizard, StartWizard | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), config (ConfigList), languagetext (Label), list (List), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), title (StaticText), wizard (Pixmap) |  |
| Wizard | Wizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ConfigList), list (List), step (Label), stepslider (Slider), text (Label), title (StaticText) |  |
| WizardLanguage | WizardLanguage | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ConfigList), languagetext (Label), list (List), step (Label), stepslider (Slider), text (Label), title (StaticText) |  |
| WizardSummary | WizardSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text (StaticText), title (StaticText) |  |
| CutListContextMenu | CutListContextMenu, FixedMenu, Menu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), menu (List), title (StaticText) | Extensions/CutListEditor |
| CutListEditor | CutListEditor | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText), title (StaticText) | Extensions/CutListEditor |
| CutlistReader | CutlistReader | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText), title (StaticText) | Extensions/DVDBurn |
| DVDMovieSelection | DVDMovieSelection, MovieSelectionSlim, MovieSelection | DescriptionBorder (Pixmap), Event (Event), Image (Pixmap), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), TrashcanSize (Label), chosenletter (Label), freeDiskSpace (Label), key_0 (StaticText), key_blue (Button), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), list (MovieList), movie_off (MultiPixmap), movie_sort (MultiPixmap), title (StaticText), waitingtext (Label) | Extensions/DVDBurn |
| DVDToolbox | DVDToolbox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), details (ScrollLabel), info (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), space_bar (Progress), space_label (StaticText), title (StaticText) | Extensions/DVDBurn |
| FileBrowser | FileBrowser_DVDBurn, FileBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), title (StaticText) | Extensions/DVDBurn |
| ProjectSettings | ProjectSettings | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), info (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | Extensions/DVDBurn |
| TitleCutter | TitleCutter | Image (Pixmap), ScreenPath (StaticText), SeekState (Label), Timeline (ServicePositionGauge), Title (StaticText), Video (VideoWindow), cutlist (List), key_help (StaticText), title (StaticText) | Extensions/DVDBurn |
| TitleList | TitleList | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), error_label (StaticText), hint (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), medium_label (MultiColorLabel), space_bar_dual (Progress), space_bar_single (Progress), space_label_dual (StaticText), space_label_single (StaticText), title (StaticText), title_label (StaticText), titles (List) | Extensions/DVDBurn |
| TitleProperties | TitleProperties | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), serviceinfo (StaticText), thumbnail (Pixmap), title (StaticText) | Extensions/DVDBurn |
| DirectoryBrowser | MediaPlayerDirectoryBrowser, FileBrowser, DirectoryBrowser | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), filelist (FileList), key_green (StaticText), key_help (StaticText), key_red (StaticText), title (StaticText) | Extensions/MediaPlayer |
| MediaPlayer | MediaPlayer | Image (Pixmap), PositionGauge (ServicePositionGauge), ScreenPath (StaticText), Title (StaticText), album (Label), albumtext (Label), artist (Label), artisttext (Label), coverArt (MediaPixmap), currenttext (Label), filelist (FileList), genre (Label), genretext (Label), key_help (StaticText), key_menu (StaticText), repeat (MultiPixmap), title (Label), titletext (Label), year (Label), yeartext (Label) | Extensions/MediaPlayer |
| MediaPlayerInfoBar | MoviePlayer, MediaPlayerInfoBar | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | Extensions/MediaPlayer |
| MediaPlayerLCDScreen | MediaPlayerLCDScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), text1 (Label), text3 (Label), text4 (Label), title (StaticText) | Extensions/MediaPlayer |
| MediaPlayerSettings | MediaPlayerSettings, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | Extensions/MediaPlayer |
| Pic_Exif | Pic_Exif | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (StaticText), menu (List), title (StaticText) | Extensions/PicturePlayer |
| Pic_Full_View | Pic_Full_View | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), file (StaticText), pic (Pixmap), play_icon (Pixmap), point (Pixmap), title (StaticText) | Extensions/PicturePlayer |
| Pic_Setup | PicturePlayerSetup, Setup, Pic_Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | Extensions/PicturePlayer |
| Pic_Thumb | Pic_Thumb | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), frame (MovingPixmap), title (StaticText) | Extensions/PicturePlayer |
| picshow | picshow | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), label (StaticText), thn (Pixmap), title (StaticText) | Extensions/PicturePlayer |
| PluginRunner | PluginRunner | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | Extensions/TuxboxPlugins |
| AnimationSetupConfig | AnimationSetupConfig | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/AnimationSetup |
| AnimationSetupScreen | AnimationSetupScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (MenuList), title (StaticText) | SystemPlugins/AnimationSetup |
| CableScanAutoScreen | Standby, CableScanAutoScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/CableScan |
| CableScanScreen | CableScanScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/CableScan |
| CableScanStatus | CableScanStatus | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), frontend (Pixmap), scan (CableScan), scan_progress (ProgressBar), scan_state (Label), title (StaticText) | SystemPlugins/CableScan |
| CAidSelect | CAidSelect | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_green (StaticText), key_red (StaticText), title (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| CIconfigMenu | CIconfigMenu | CAidList (StaticText), CAidList_desc (StaticText), Image (Pixmap), ScreenPath (StaticText), ServiceList_desc (StaticText), ServiceList_info (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| CIselectMainMenu | CIselectMainMenu | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), title (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| easyCIconfigMenu | easyCIconfigMenu | CAidList (StaticText), CAidList_desc (StaticText), Image (Pixmap), ScreenPath (StaticText), ServiceList_desc (StaticText), ServiceList_info (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| myChannelSelection | myChannelSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), list (createServiceList), title (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| myProviderSelection | myProviderSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), list (createServiceList), title (StaticText) | SystemPlugins/CommonInterfaceAssignment |
| DefaultServiceScan | DefaultServiceScan | FrontendInfo (FrontendInfo), Image (Pixmap), ScreenPath (StaticText), Title (Label), key_green (Label), key_red (Label), network (Label), pass (Label), scan (CScan), scan_progress (ProgressBar), scan_state (Label), servicelist (FIFOList), title (StaticText), transponder (Label) | SystemPlugins/DefaultServicesScanner |
| DefaultServicesScannerPlugin | DefaultServicesScannerPlugin, ScanSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/DefaultServicesScanner |
| DiseqcTester | DiseqcTester | CmdText (StaticText), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), failed_counter (StaticText), overall_progress (Progress), progress_list (List), sub_progress (Progress), succeeded_counter (StaticText), title (StaticText), untestable_counter (StaticText), witherrors_counter (StaticText) | SystemPlugins/DiseqcTester |
| DiseqcTesterNimSelection | DiseqcTesterNimSelection, NimSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_info (StaticText), key_red (StaticText), key_yellow (StaticText), nimlist (List), title (StaticText) | SystemPlugins/DiseqcTester |
| DiseqcTesterTestTypeSelection | DiseqcTesterTestTypeSelection, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/DiseqcTester |
| FCCSetup | FCCSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/FastChannelChange |
| FastScanAutoScreen | Standby, FastScanAutoScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/FastScan |
| FastScanScreen | FastScanScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/FastScan |
| FastScanStatus | FastScanStatus | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), frontend (Pixmap), scan_progress (ProgressBar), scan_state (Label), title (StaticText) | SystemPlugins/FastScan |
| OpentvZapper_Setup | OpentvZapper_Setup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/OpentvZapper |
| OpentvZapperDaysScreen | OpentvZapperDaysScreen, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/OpentvZapper |
| ONIDTSIDScreen | ONIDTSIDScreen, TunerScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/PositionerSetup |
| PositionerSetup | PositionerSetup | AGC (Label), BER (Label), FEC (Label), Frequency (Label), Image (Pixmap), Lock (Label), SNR (Label), ScreenPath (StaticText), Symbolrate (Label), Title (StaticText), agc_bar (TunerInfo), agc_percentage (TunerInfo), ber_bar (TunerInfo), ber_value (TunerInfo), fec_value (Label), frequency_value (Label), key_info (StaticText), key_menu (StaticText), list (ConfigList), lock_off (Pixmap), lock_on (Pixmap), lock_state (TunerInfo), rotorstatus (Label), snr_bar (TunerInfo), snr_db (TunerInfo), snr_percentage (TunerInfo), status_bar (Label), symbolrate_value (Label), title (StaticText) | SystemPlugins/PositionerSetup |
| PositionerSetupLog | PositionerSetupLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_red (Button), list (ScrollLabel), title (StaticText) | SystemPlugins/PositionerSetup |
| RotorNimSelection | RotorNimSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), nimlist (MenuList), title (StaticText) | SystemPlugins/PositionerSetup |
| TunerScreen | TunerScreen | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/PositionerSetup |
| SABnzbdSetupScreen | NetworkServiceSetup, SABnzbdSetupScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), autostartstatus_summary (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), labactive (Label), labrun (Label), labstop (Label), status_summary (StaticText), title (StaticText) | SystemPlugins/SABnzbdSetup |
| SecParameterSetup | SecParameterSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/SatelliteEquipmentControl |
| Satfinder | Satfinder, ScanSetup, Setup | Frontend (FrontendStatus), HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/Satfinder |
| SatfinderExtra | SatfinderExtra, Satfinder, ScanSetup, Setup | Frontend (FrontendStatus), HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), introduction (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), onid (StaticText), pos (StaticText), title (StaticText), tsid (StaticText) | SystemPlugins/Satfinder |
| SkinSetupConfig | SkinSetupConfig, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), thumb (Pixmap), title (StaticText) | SystemPlugins/SkinConfig |
| BackupFiles | BackupFiles | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | SystemPlugins/ViX |
| BackupSelection | BackupSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/ViX |
| DeviceMountSetup | DeviceMountSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (Label), key_menu (StaticText), key_red (Label), key_yellow (StaticText), lab1 (Label), title (StaticText) | SystemPlugins/ViX |
| ImageBackup | ImageBackup | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | SystemPlugins/ViX |
| ImageManagerDownload | ImageManagerDownload | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Button), key_red (Button), lab1 (Label), list (ChoiceList), title (StaticText) | SystemPlugins/ViX |
| ImageManagerSetup | ImageManagerSetup, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/ViX |
| IpkgInstaller | IpkgInstaller | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/ViX |
| KexecWarning | KexecWarning, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) | SystemPlugins/ViX |
| PackageManager | PackageManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_next (StaticText), key_previous (StaticText), key_red (StaticText), list (List), title (StaticText) | SystemPlugins/ViX |
| PackageManagerSummary | PackageManagerSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | SystemPlugins/ViX |
| RestoreWizard | StartWizard, RestoreWizard | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (ConfigList), languagetext (Label), list (List), rc (MultiPixmap), step (Label), stepslider (Slider), text (Label), title (StaticText), wizard (Pixmap) | SystemPlugins/ViX |
| VIXBackupManager | VIXBackupManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backupstatus (Label), key_green (Button), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (MenuList), title (StaticText) | SystemPlugins/ViX |
| VIXBackupManagerLogView | VIXBackupManagerLogView, TextBox | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_red (Button), title (StaticText) | SystemPlugins/ViX |
| VIXBackupManagerMenu | VIXBackupManagerMenu, Setup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), title (StaticText) | SystemPlugins/ViX |
| VIXDevicesPanel | VIXDevicesPanel | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), list (List), title (StaticText) | SystemPlugins/ViX |
| VIXImageManager | VIXImageManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), backupstatus (Label), key_blue (Button), key_green (Button), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), list (MenuList), title (StaticText) | SystemPlugins/ViX |
| VIXIPKInstaller | VIXIPKInstaller | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), key_green (Button), key_red (Button), key_yellow (Button), lab1 (Label), list (MenuList), title (StaticText) | SystemPlugins/ViX |
| VIXScriptRunner | VIXScriptRunner, IpkgInstaller | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/ViX |
| VIXSoftcamLog | VIXSoftcamLog | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), list (ScrollLabel), title (StaticText) | SystemPlugins/ViX |
| VIXSoftcamManager | VIXSoftcamManager | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), activecam (Label), key_blue (Button), key_green (Button), key_info (StaticText), key_menu (StaticText), key_red (Button), key_yellow (Button), lab1 (Label), lab2 (Label), title (StaticText) | SystemPlugins/ViX |
| VIXStartCam | VIXStartCam | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), connect (MultiPixmap), lab1 (Label), title (StaticText) | SystemPlugins/ViX |
| VIXStopCam | VIXStopCam | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), connect (MultiPixmap), lab1 (Label), title (StaticText) | SystemPlugins/ViX |
| VIXSwap | VIXSwap | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), active (Label), autostart_off (Pixmap), autostart_on (Pixmap), inactive (Label), key_blue (Label), key_green (Label), key_red (Label), key_yellow (Label), lab1 (Label), lab2 (Label), lab3 (Label), lab4 (Label), labplace (Label), labsize (Label), swapactive_summary (StaticText), swapname_summary (StaticText), title (StaticText) | SystemPlugins/ViX |
| XtraPluginsSelection | Setup, XtraPluginsSelection | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), config (FileList), key_green (StaticText), key_red (StaticText), title (StaticText) | SystemPlugins/ViX |
| XtraPluginsSelectionSummary | PluginBrowserSummary, XtraPluginsSelectionSummary, ScreenSummary | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), desc (StaticText), entry (StaticText), title (StaticText) | SystemPlugins/ViX |
| VideoClippingCoordinates | VideoClippingCoordinates | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), cancel (Button), config (ConfigList), config_actions (DummyActions), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), ok (Button), title (StaticText) | SystemPlugins/VideoClippingSetup |
| VideoEnhancementPreview | VideoEnhancementPreview | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/VideoEnhancement |
| VideoEnhancementSetup | VideoEnhancementSetup | HelpWindow (Pixmap), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), VirtualKB (DummyActions), config (ConfigList), config_actions (DummyActions), description (Label), footnote (Label), key_blue (StaticText), key_green (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), title (StaticText) | SystemPlugins/VideoEnhancement |
| FullHDTestScreen | FullHDTestScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | SystemPlugins/VideoTune |
| OverscanTestScreen | OverscanTestScreen | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | SystemPlugins/VideoTune |
| VideoFinetune | VideoFinetune | Canvas (CanvasSource), Image (Pixmap), ScreenPath (StaticText), Title (StaticText), title (StaticText) | SystemPlugins/VideoTune |
| WlanScan | WlanScan | Image (Pixmap), ScreenPath (StaticText), Title (StaticText), info (StaticText), key_green (StaticText), key_red (StaticText), key_yellow (StaticText), list (List), title (StaticText) | SystemPlugins/WirelessLan |
| WlanStatus | WlanStatus | BSSID (StaticText), ESSID (StaticText), IF (StaticText), IFtext (StaticText), Image (Pixmap), LabelBSSID (StaticText), LabelBitrate (StaticText), LabelChannel (StaticText), LabelESSID (StaticText), LabelEnc (StaticText), LabelEncType (StaticText), LabelFrequency (StaticText), LabelFrequencyNorm (StaticText), LabelQuality (StaticText), LabelSignal (StaticText), ScreenPath (StaticText), Statustext (StaticText), Title (StaticText), bitrate (StaticText), channel (StaticText), enc (StaticText), encryption_type (StaticText), frequency (StaticText), frequency_norm (StaticText), key_red (StaticText), quality (StaticText), signal (StaticText), statuspic (MultiPixmap), title (StaticText) | SystemPlugins/WirelessLan |
