# Skin catalog - hdsatelit

Source: branch `main`, commit of 2026-12-26

| Item | Count |
|---|---|
| skin.py attributes | 88 |
| XML tags read by skin.py | 25 |
| Renderer | 31 |
| Converter | 108 |
| Sources | 27 |
| Screens (core) | 464 |
| Screens (plugins) | 47 |
| Screens with a default skin | 259 |
| Screens in data/ XML files (TV) | 103 |
| Screens in data/ XML files (display/LCD) | 6 |

## skin.py attributes

`alphaBlend`, `alphaTest`, `alphatest`, `animationMode`, `backgroundColor`, `backgroundColorSelected`, `backgroundGradient`, `backgroundPixmap`, `borderColor`, `borderWidth`, `cornerRadius`, `enableWrapAround`, `entryFont`, `flags`, `font`, `fontScale`, `foregroundColor`, `foregroundColorSelected`, `foregroundGradient`, `hAlign`, `halign`, `headerFont`, `horizontalAlignment`, `id`, `itemAlignment`, `itemBorderColorSelected`, `itemBorderWidthSelected`, `itemCornerRadius`, `itemCornerRadiusSelected`, `itemGradient`, `itemGradientSelected`, `itemHeight`, `itemSpacing`, `itemWidth`, `listOrientation`, `noWrap`, `orientation`, `padding`, `pixmap`, `pointer`, `position`, `scale`, `scaleFlags`, `scrollbarBackgroundColor`, `scrollbarBorderColor`, `scrollbarBorderWidth`, `scrollbarForegroundColor`, `scrollbarMode`, `scrollbarOffset`, `scrollbarRadius`, `scrollbarScroll`, `scrollbarSliderBorderColor`, `scrollbarSliderBorderWidth`, `scrollbarSliderForegroundColor`, `scrollbarWidth`, `scrollText`, `secondfont`, `secondFont`, `seek_pointer`, `seekPointer`, `selection`, `selectionBackgroundColor`, `selectionDisabled`, `selectionForegroundColor`, `selectionPixmap`, `separatorLineColor`, `separatorLineSize`, `shadowColor`, `shadowOffset`, `size`, `spacingColor`, `text`, `textBorderColor`, `textBorderWidth`, `textOffset`, `textPadding`, `title`, `transparent`, `underline`, `vAlign`, `valign`, `valueColor`, `valueFont`, `verticalAlignment`, `widgetBorderColor`, `widgetBorderWidth`, `wrap`, `zPosition`

## Accepted values per attribute

| Attribute | Values |
|---|---|

Legacy aliases (old name -> current name): 

Accepted coordinate tokens: 

## Skin parameters read by the code (1)

| Parameter | Used in |
|---|---|
| `VirtualKeyboardNativeIcons` | image:Screens/VirtualKeyBoard.py |

## Font aliases read by the code (2)

`HdsExtensiiButon`, `HdsExtensiiFila`

## Colors

- Built-in names: 
- Window style colors: Background, LabelForeground, ListboxBackground, ListboxForeground, ListboxMarkedAndSelectedBackground, ListboxMarkedAndSelectedForeground, ListboxMarkedBackground, ListboxMarkedForeground, ListboxSelectedBackground, ListboxSelectedForeground, ScrollbarBackground, ScrollbarBorder, ScrollbarForeground, SliderBackground, SliderBorder, SliderForeground, WindowTitleBackground, WindowTitleForeground
- Converted window style names: {}
- Named gradients in <colors>: yes
- User overlay: None
- Native color schemes: no
- Color parameters: 
- Screens with color buttons: 241, widget types: {'StaticText': 382, 'Button': 190, 'Label': 114, 'tasta': 12, 'Boolean': 8}

## Attributes read by Python widgets (77)

`actionButtonsPos`, `activeColor`, `alignment`, `allVisible`, `autoresizeMode`, `backgroundColor`, `backgroundColors`, `baseResolution`, `bColor`, `bubbletextBackgroundColor`, `bubbletextFont`, `bubbletextPadding`, `buttonCornerRadius`, `cornerRadius`, `currentPageStyle`, `defaultPerType`, `delayPic`, `elements`, `emptyText`, `EventFontMulti`, `EventFontSingle`, `fColor`, `font`, `foregroundColor`, `foregroundColors`, `halign`, `hdsIcon`, `hdsProgressRole`, `hidePip`, `itemHeight`, `itemWidth`, `layoutStyle`, `linesize`, `linewidth`, `logoType`, `logoVersion`, `margin`, `maxPages`, `mode`, `nextEvent`, `nexts`, `noLabel`, `noneColor`, `NumberOfItems`, `numOfSpaces`, `nxtEvents`, `orientation`, `path`, `permanent`, `picD`, `picL`, `picPage`, `picPageCurrent`, `picR`, `picU`, `pixmap`, `pixmaps`, `pixmapsDisabled`, `position`, `renderType`, `scrollbarMode`, `secondfont`, `separatorLineColor`, `separatorLineThickness`, `showIcons`, `size`, `snglEvent`, `spacing`, `spacingPixmapText`, `textBackColor`, `textColors`, `textOffset`, `title`, `transparent`, `usedImage`, `vecini`, `zPosition`

## Renderer

| Renderer | GUI widget | Own attributes |
|---|---|---|
| BoxLogo | ePixmap | halign, logoType, logoVersion |
| Canvas | eCanvas |  |
| EGclock | eCanvas | backgroundColor, bColor, fColor, foregroundColor, linesize, linewidth |
| EtAnalogClockLCD |  |  |
| FixedLabel | eLabel |  |
| FrontpanelLed |  |  |
| HdsRandatoareStraine | ePixmap |  |
| HdsSysIcon | ePixmap | hdsIcon |
| Label | eLabel |  |
| LcdPicon |  |  |
| Listbox | eListbox |  |
| NextEvent | eLabel |  |
| Picon | ePixmap | defaultPerType, mode, path, vecini |
| Pig | eVideoWidget | cornerRadius, hidePip |
| Pixmap | ePixmap | pixmaps |
| PositionGauge | ePositionGauge |  |
| PrimeTime |  |  |
| Progress | eSlider | hdsProgressRole |
| QRCode |  |  |
| Renderer |  |  |
| RollerCharLCD |  |  |
| RollerCharLCDLong |  |  |
| RunningText | eWidget | backgroundColor, position, size, transparent, zPosition |
| VReference |  |  |
| VWatches |  |  |
| VWeatherUpdater | eLabel |  |
| VtiEmuInfo |  |  |
| VtiImageVersion |  |  |
| YWeatherPicon |  | path |
| ZZPicon |  |  |
| pstrRndr | ePixmap |  |

## Converter

| Converter | Recognized arguments |
|---|---|
| BitrateInfo | Audio, AudioValue, Video, VideoValue |
| ChannelNumbers | australia, dvb-t, europe |
| ClockToText | AsLength, Date, InMinutes, Timestamp, WithSeconds |
| Combine |  |
| ConditionalShowHide | Blink, Invert |
| ConfigEntryTest |  |
| Converter |  |
| EGAnalogic |  |
| EGExtraInfo | CamName, CryptoBar, E-C-N, EcmInfo, NetInfo |
| EtAnalogClock |  |
| EventName | Description, ExtendedDescription, FullDescription |
| EventTime | Duration, EndTime, Progress, Remaining, StartTime |
| ExtremeInfo | protocol |
| FrontendInfo | AGC, BER, DVB-C, DVB-S, DVB-T, DvbBER, DvbSNRdB, NUMBER, SNR, SNRdB, TYPE |
| HbbtvApplicationInfo |  |
| HdsAccesTema | hops |
| HdsCommon | _dec, _thou, DAB, dab, hops, local, t2mi, viper4k, viper4kv20 |
| HdsConvertoareStraine | All, apid, Beta, CheckSourceBoolean, city, cityarea, cityareacountry, citycountry, citycountryarea, Conax, CPU, CPULoad, CPUSpeed, Crw, CryptoBar, CryptoInfo, CryptoNameCaid, CryptoSpecial, date, default, EventDescription, EventExtendedDescription, EventFullDescription, EventName, FanSpeed, Fec, feelslike, feelslike_max, feelslike_min, FlashInfo, fps, Frequency, Full, Genre, GenreList, HDDSpace, HDDTemp, humidity, Invert, Ird, IsCable, IsCableC, IsCableC2, IsSatellite, IsSatelliteS, IsSatelliteS2, IsTerrestrial, IsTerrestrialT, IsTerrestrialT2, Lock, MediaInfo, MediaInfoShort, meteocode, Modulation, MPEG, Nagra, Name, Nds, NetSpace, observationpoint, observationPoint, observationtime, onid, OrbitalPosition, OrbitalPositionOrTunerSystem, picon, PIDInfo, PidInfo, Pixmap, pmtpid, Polarization, prcpid, pressure_average, pressure_current, ProviderName, RadioTextIfNoEvent, raintext, RAMInfo, Rating, RatingTextAndColor, ResolutionString, RtpTextIfNoEvent, Seca, ServiceInfo, ServicelistRef, ServiceName, ServiceRef, Short, ShortDescription, sid, SmallRating, SNRStream, stereo, sunrise, sunset, SwapInfo, SymbolRate, tbps, Temperature, temperature_current, temperature_high, temperature_low, temperature_text, Times, TransponderFEC, TransponderFrequency, TransponderInfo, TransponderInfo2line, TransponderModulation, TransponderPolarization, TransponderSymbolRate, tsid, TunerSystem, TunerType, txtpid, umbrellaindex, USBSpace, uvindex, uvindex_max, Via, VideoCodec, visibility, visibility_max, vpid, weathericon, weathersource, weekday, weekshortday, winddir, winddirarrow, winddirname, winddirshort, winddirsign, winddisplay, winddisplay_max, windgusts, windgusts_max, windspeed, windspeed_max, xres, yahoocode, yres |
| HdsDataArabic |  |
| HdsInfo | CodecBar, Dashes, FirstBar, FROM BOUQUET, Hex, IfNoNumber, IfNumber, Infobar, Mbps, NoAccess, Retea, Short, Upper |
| HdsInfoTehnice |  |
| HdsLang |  |
| HdsLang_ar |  |
| HdsLang_bg |  |
| HdsLang_ca |  |
| HdsLang_cs |  |
| HdsLang_da |  |
| HdsLang_de |  |
| HdsLang_el |  |
| HdsLang_es |  |
| HdsLang_et |  |
| HdsLang_fa |  |
| HdsLang_fi |  |
| HdsLang_fr |  |
| HdsLang_fy |  |
| HdsLang_gl |  |
| HdsLang_he |  |
| HdsLang_hr |  |
| HdsLang_hu |  |
| HdsLang_id |  |
| HdsLang_is |  |
| HdsLang_it |  |
| HdsLang_ka |  |
| HdsLang_ku |  |
| HdsLang_lt |  |
| HdsLang_lv |  |
| HdsLang_mk |  |
| HdsLang_nb |  |
| HdsLang_nl |  |
| HdsLang_nn |  |
| HdsLang_pl |  |
| HdsLang_pt |  |
| HdsLang_pt_br |  |
| HdsLang_ro |  |
| HdsLang_ru |  |
| HdsLang_sk |  |
| HdsLang_sl |  |
| HdsLang_sq |  |
| HdsLang_sr |  |
| HdsLang_sv |  |
| HdsLang_th |  |
| HdsLang_tr |  |
| HdsLang_uk |  |
| HdsLang_uz |  |
| HdsLang_vi |  |
| HdsLang_zh_cn |  |
| HdsLang_zh_hk |  |
| HdsLanguageGrid | default, fonts, itemHeight, template, templates |
| HdsListaDescriere |  |
| HdsMetadateEvent |  |
| HdsReteaPictograma |  |
| HdsSignal | Box, Full, Label, Local, NoBox, Number, Stat, Upper |
| HdsTransmis |  |
| HdsVpnStare |  |
| MenuEntryCompare |  |
| MovieInfo | FileSize, MetaDescription, RecordServiceName, ShortDescription |
| Poll |  |
| ProgressToText | InPercent |
| RdsInfo | RadioText, RasInteractiveAvailable, RtpText |
| RemainingToText | InSeconds, NoSeconds, OnlyMinute, OnlyMinute2, Percentage, WithSeconds |
| RemoteControlInfo | Battery, BatteryLow, Connected, Name, Signal |
| SensorToText |  |
| ServiceInfo | AC3, AudioPid, DTS, Framerate, HasTelext, IsCrypted, IsHDR, IsHDR10, IsHLG, IsMultichannel, IsSDR, IsSoftCSA, IsWidescreen, OnId, PcrPid, PmtPid, Sid, SubservicesAvailable, TransferBPS, TsId, TxtPid, VideoHeight, VideoPid, VideoWidth |
| ServiceName | NameOnly, Provider, Reference |
| ServicePosition | Compact, Detailed, EndTime, Gauge, Length, Negate, OnlyMinute, Position, Remaining, ShowHours, ShowNoSeconds, ShowNoSeconds2, Summary |
| ServiceTime | Duration, EndTime, StartTime |
| SmartInfo |  |
| StaticMultiList |  |
| StaticText |  |
| Streaming |  |
| Streaming2 |  |
| StringList |  |
| StringListSelection |  |
| TemplatedMultiContent | default, fonts, itemHeight, template, templates |
| TrackInfo |  |
| TunerInfo |  |
| VExtraNumText |  |
| VServiceOrbitalPosition |  |
| VWeather | title |
| ValueBitTest |  |
| ValueRange |  |
| ValueToPixmap | LanguageCode, Path |
| VfdDisplay | clock, loop, noblink, nothing, nozero, number |
| VtiInfo |  |
| VtiTempFan |  |
| XmlMultiContent | fonts, modes |
| genre |  |
| pstrCnvrt |  |

## Screens

| Class | Skin names looked up | Widgets | Plugin |
|---|---|---|---|
| _Baza | _Baza | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) |  |
| _Baza_Ecran | HdsPornireMultipla, _Baza_Ecran | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), nota (StaticText) |  |
| _EcranCartele | _EcranCartele | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| _HdsMeniuInPregatire | _HdsMeniuInPregatire | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| _Lista | _Lista | ScreenPath (StaticText), Title (StaticText), cum (_Nota), cum_titlu (Label), detalii (_Nota), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), subtitlu (Label), titlu (Label) |  |
| _StickBaza | _StickBaza, HdsPornireMultipla | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), nota (StaticText) |  |
| _TasteCautare | _TasteCautare, HdsVirtualKeyBoardNou, VirtualKeyBoard | ScreenPath (StaticText), Title (StaticText), country (StaticText), header (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), language (Label), locale (Label), prompt (Label), text (CampText) |  |
| About | About | AboutScrollLabel (ScrollLabel), CPUInfo (StaticText), EnigmaVersion (StaticText), FPVersion (StaticText), HDDHeader (StaticText), HintText (StaticText), ImageVersion (StaticText), KernelVersion (StaticText), RAMInfo (StaticText), ReceiverName (StaticText), ScreenPath (StaticText), StorageInfo (StaticText), Title (StaticText), TunerHeader (StaticText), Uptime (StaticText), hddA (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| AdapterSetup | AdapterSetup | Adapter (StaticText), Adaptertext (StaticText), DNS1 (StaticText), DNS1text (StaticText), DNS2 (StaticText), DNS2text (StaticText), Gateway (StaticText), Gatewaytext (StaticText), HelpWindow (Pixmap), IP (StaticText), IPtext (StaticText), Mask (StaticText), Netmasktext (StaticText), ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), config (ConfigList), introduction (StaticText), introduction2 (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| AdapterSetupConfiguration | AdapterSetupConfiguration | IF (StaticText), IFtext (StaticText), ScreenPath (StaticText), Statustext (StaticText), Title (StaticText), description (StaticText), key_help (StaticText), key_red (StaticText), menulist (MenuList), statuspic (MultiPixmap) |  |
| AfisCanale | AfisCanale | ScreenPath (StaticText), Title (StaticText), afis (Pixmap), key_help (StaticText), sigla (Pixmap), sursa (Label) |  |
| AlegeFurnizor | HdsListaCanaleSimpla, SimpleChannelSelection, AlegeFurnizor | Event (ServiceEvent), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), hdsAcumEticheta (StaticText), hdsAcumNume (StaticText), hdsDespreAles (StaticText), hdsDespreAles2 (StaticText), hdsFavMesaj (StaticText), hdsFavTasta (StaticText), hdsFelAles (StaticText), hdsListaGoala (StaticText), hdsTpAles (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), list (ServiceList), screen_path (StaticText) |  |
| Alegere | Alegere, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| AlegereDinLista | AlegereDinLista, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| AudioSelection | AudioSelection | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_blue (Boolean), key_green (Boolean), key_help (StaticText), key_red (Boolean), key_yellow (Boolean), streams (List) |  |
| AXBlueServiceInfo | AXBlueServiceInfo, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| BandaPrograme | BandaPrograme | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| BouquetSelector | BouquetSelector | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), menu (MenuList) |  |
| CamInfo | CamInfo | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), text (ScrollLabel) |  |
| CamSetup | CamSetup | ScreenPath (StaticText), Title (StaticText), detalii (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), stare (Label) |  |
| Carduri | Carduri | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| ChannelContextMenu | ChannelContextMenu | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), menu (ChoiceList) |  |
| ChannelSelection | HdsListaCanale, ChannelSelection | Event (ServiceEvent), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), hdsAcumEticheta (StaticText), hdsAcumNume (StaticText), hdsDespreAles (StaticText), hdsDespreAles2 (StaticText), hdsFavMesaj (StaticText), hdsFavTasta (StaticText), hdsFelAles (StaticText), hdsListaGoala (StaticText), hdsTpAles (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), list (ServiceList), screen_path (StaticText) |  |
| ChannelSelectionBase | ChannelSelectionBase | ScreenPath (StaticText), Title (StaticText), hdsAcumEticheta (StaticText), hdsAcumNume (StaticText), hdsDespreAles (StaticText), hdsDespreAles2 (StaticText), hdsFavMesaj (StaticText), hdsFavTasta (StaticText), hdsFelAles (StaticText), hdsListaGoala (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), list (ServiceList), screen_path (StaticText) |  |
| ChannelSelectionRadio | HdsListaCanaleRadio, ChannelSelectionRadio | Event (ServiceEvent), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), hdsAcumEticheta (StaticText), hdsAcumNume (StaticText), hdsDespreAles (StaticText), hdsDespreAles2 (StaticText), hdsFavMesaj (StaticText), hdsFavTasta (StaticText), hdsFelAles (StaticText), hdsListaGoala (StaticText), hdsTpAles (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), list (ServiceList), screen_path (StaticText) |  |
| ChapterZap | ChapterZap | ScreenPath (StaticText), Title (StaticText), chapter (Label), key_help (StaticText), number (Label) |  |
| ChoiceBox | ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| CiAssignment | HdsListaCanaleSimpla, SimpleChannelSelection, CiAssignment | ScreenPath (StaticText), Title (StaticText), entries (ConfigList), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), text (Label) |  |
| CiSelection | CiSelection | ScreenPath (StaticText), Title (StaticText), key_green (Label), key_help (StaticText), key_red (Label), text (Label) |  |
| CleanupWizard | CleanupWizard | ScreenPath (StaticText), Title (StaticText), VKeyIcon (Boolean), ghid (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), languagetext (Label), lista (MenuList) |  |
| ConfigLNB | ConfigLNB, NimSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), status (StaticText) |  |
| Console | Console | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (_TextConsola) |  |
| DefaultSatLists | DefaultSatLists, StartWizard | ScreenPath (StaticText), Title (StaticText), arrowdown (MovingPixmap), arrowup (MovingPixmap), arrowup2 (MovingPixmap), config (ConfigList), key_help (StaticText), languagetext (Label), list (List), rc (MovingPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) |  |
| DefaultWizard | DefaultWizard | ScreenPath (StaticText), Title (StaticText), arrowdown (MovingPixmap), arrowup (MovingPixmap), arrowup2 (MovingPixmap), config (ConfigList), key_help (StaticText), languagetext (Label), list (List), rc (MovingPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) |  |
| Dish | Dish | Dishpixmap (BlinkingPixmapConditional), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| DreamPackageWizard | DreamPackageWizard | ScreenPath (StaticText), Title (StaticText), arrowdown (MovingPixmap), arrowup (MovingPixmap), arrowup2 (MovingPixmap), config (ConfigList), key_help (StaticText), languagetext (Label), list (List), rc (MovingPixmap), step (Label), stepslider (Slider), text (Label), wizard (Pixmap) |  |
| DVDSummary | DVDSummary | ScreenPath (StaticText), Title (StaticText), chapter (Label), key_help (StaticText) |  |
| EcranBaraMouse | EcranBaraMouse | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| EcranButonAles | EcranButonAles | ScreenPath (StaticText), Title (StaticText), fond (Label), key_help (StaticText), text (Label) |  |
| EcranCursor | EcranCursor | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), sageata (Pixmap) |  |
| EcranDespre | HdsDespre, EcranDespre | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label), versiune (Label) |  |
| EcranKodi | EcranKodi | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), stare (Label) |  |
| EcranManual | HdsSetari, EcranManual | ScreenPath (StaticText), Title (StaticText), ajutor (Label), config (ConfigList), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| EcranMesaj | HdsMesaj, EcranMesaj | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label), titlu (Label) |  |
| EcranNotita | HdsRecoveryNotice, EcranNotita | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), mesaj (Label), ora (Label), titlu (Label) |  |
| EcranOsd | HdsOsd, EcranOsd | ScreenPath (StaticText), Title (StaticText), calitate (Label), campuri (Label), et_calitate (Label), et_semnal (Label), key_help (StaticText), plin_calitate (Label), plin_semnal (Label), semnal (Label), titlu (Label) |  |
| EcranPrincipal | HdsPrincipal, EcranPrincipal | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), stare (Label) |  |
| EcranScaner | EcranScaner | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| EcranSetari | HdsSetari, EcranSetari | ScreenPath (StaticText), Title (StaticText), ajutor (Label), config (ConfigList), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| EcranText | HdsText, EcranText | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (ScrollLabel) |  |
| Efecte | Efecte, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| EliminareAplicatie | EliminareAplicatie | ScreenPath (StaticText), Title (StaticText), butoane (MenuList), etichete (Label), icoana (Pixmap), jurnal (MenuList), key_help (StaticText), nota (Label), pista (Label), semn (Label), stare (Label), subtitlu (Label), titlu (Label), valori (Label) |  |
| EPGSelection | EPGSelectionMulti, EPGSelection | Event (Event), ScreenPath (StaticText), Service (ServiceEvent), Title (StaticText), date (Label), hds_timer_hint (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), list (EPGList), more_button (Pixmap), more_button_sel (Pixmap), more_text (Label), next_button (Pixmap), next_button_sel (Pixmap), next_text (Label), now_button (Pixmap), now_button_sel (Pixmap), now_text (Label) |  |
| Eroare | Eroare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) |  |
| EventViewEPGSelect | EventView, EventViewEPGSelect | Event (HdsSursaEvent), FullDescription (ScrollLabel), ScreenPath (StaticText), Service (HdsSursaServiciu), Title (StaticText), channel (Label), datetime (Label), duration (Label), epg_description (ScrollLabel), epg_eventname (Label), hds_timer_hint (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button) |  |
| EventViewSimple | EventView, EventViewSimple | Event (HdsSursaEvent), FullDescription (ScrollLabel), ScreenPath (StaticText), Service (HdsSursaServiciu), Title (StaticText), channel (Label), datetime (Label), duration (Label), epg_description (ScrollLabel), epg_eventname (Label), hds_timer_hint (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button) |  |
| FactoryReset | MessageBox, FactoryReset | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| FallbackTimerClass | FallbackTimerClass | ScreenPath (StaticText), Title (StaticText), cancel (Pixmap), canceltext (Label), config (ConfigList), description (StaticText), footnote (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), ok (Pixmap), oktext (Label), status (StaticText) |  |
| FereastraNoPAT | FereastraNoPAT, HdsEcranNegru | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| FixedMenu | FixedMenu | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), menu (List), title (StaticText) |  |
| FontSetup | HdsMarimeText, FontSetup | ScreenPath (StaticText), Title (StaticText), ajutor (Label), eticheta (Label), glisor (ProgressBar), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), maxim (Label), minim (Label), procent (Label), stare (Label), titlu_proba (Label) |  |
| Globals | Globals | CurrentTime (Clock), OnlineStableUpdateState (OnlineUpdateStableCheck), OnlineUnstableUpdateState (OnlineUpdateUnstableCheck), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HarddiskFsckSelection | HarddiskSelection, HarddiskFsckSelection | ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), key_help (StaticText) |  |
| HarddiskSelection | HarddiskSelection | ScreenPath (StaticText), Title (StaticText), hddlist (MenuList), key_help (StaticText) |  |
| HarddiskSetup | HdsDiscAdministrare, HarddiskSetup | ScreenPath (StaticText), Title (StaticText), bus (Label), capacity (Label), initialize (Pixmap), initializetext (Label), key_help (StaticText), model (Label), montaretext (Label), staretext (Label) |  |
| HarddiskWait | HdsDiscAsteptare, HarddiskWait | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), timp (Label), wait (Label) |  |
| HbbTVWindow | HdsHbbtvExtern, HbbTVWindow | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsAbout | HdsAbout, HdsInformatiiTabel | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), text (_TextBrut) |  |
| HdsAccesSsh | HdsAccesSsh | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), alarma (StaticText), brut (ScrollLabel), chei (StaticText), cum (StaticText), despre (StaticText), eticheta (StaticText), key_blue (StaticText), key_help (StaticText), list (MenuList), mesaj (StaticText), parola (StaticText), rand (StaticText), titlu (StaticText) |  |
| HdsActualizarePiste | HdsActualizarePiste | ScreenPath (StaticText), Title (StaticText), detalii (Label), indiciu (Label), key_help (StaticText), stare (Label), titlu (Label) |  |
| HdsActualizari | HdsActualizariScreen, HdsActualizari | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (ScrollLabel), stare (Label) |  |
| HdsAdaugaFeed | HdsAdaugaFeed | ScreenPath (StaticText), Title (StaticText), eroare (Label), et0 (Label), et1 (Label), fond0 (Label), fond1 (Label), indiciu (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), nota (Label), semnEroare (Label), tastaOk (Label), val0 (Label), val1 (Label) |  |
| HdsAfisaj | HdsAfisaj | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| HdsAfisajColor | HdsAfisajColor | ScreenPath (StaticText), Title (StaticText), cadru (Pixmap), key_help (StaticText) |  |
| HdsAfisajEditare | HdsAfisajEditare | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (Label), key_help (StaticText), key_red (Label) |  |
| HdsAfisajPosta | HdsAfisajPosta | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (Label), key_help (StaticText), key_red (Label) |  |
| HdsAfisajTableta | HdsAfisajTableta | ScreenPath (StaticText), Title (StaticText), adresa (Label), config (ConfigList), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), nota (Label), qr (CanvasSource), stare (Label) |  |
| HdsAjutorCuprins | HdsAjutorCuprins, HdsAjutorLista | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), masura (Label), stare (Label) |  |
| HdsAjutorLista | HdsAjutorLista | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), masura (Label), stare (Label) |  |
| HdsAjutorPagina | HdsAjutorPagina | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), masura (Label), online (Label), stare (Label) |  |
| HdsAlegePoza | HdsAlegePoza | ScreenPath (StaticText), Title (StaticText), buton_rosu (Label), buton_verde (Label), key_help (StaticText), stare (Label) |  |
| HdsAlegeSubtitrare | HdsAlegeSubtitrare | ScreenPath (StaticText), Title (StaticText), key_green (Label), key_help (StaticText), key_red (Label), stare (Label) |  |
| HdsAltaTasta | HdsAltaTasta, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| HdsAnalizaFluxEcran | HdsAnalizaFlux, HdsAnalizaFluxEcran | ScreenPath (StaticText), Title (StaticText), indemn (Label), key_help (StaticText), progres (ProgressBar), text (ScrollLabel) |  |
| HdsAnuntActualizare | HdsAnuntActualizare | ScreenPath (StaticText), Title (StaticText), key_green (Label), key_help (StaticText), key_red (Label), nota (Label), text (ScrollLabel), titlu (Label) |  |
| HdsAnuntRetea | HdsAnuntRetea | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), pictograma (Pixmap), text (Label) |  |
| HdsAnuntStocare | HdsAnuntStocare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), taste (Label), text (Label) |  |
| HdsAparateReteaScreen | HdsAparateReteaScreen | ScreenPath (StaticText), Title (StaticText), cum (Label), cum_titlu (Label), detalii (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), subtitlu (Label), titlu (Label) |  |
| HdsAplicatii | HdsAplicatii | ScreenPath (StaticText), Title (StaticText), derulare (componenta), descriere (StaticText), extensii (Label), gol (Label), key_help (StaticText), subtitlu (StaticText), taste (StaticText), titlu (StaticText) |  |
| HdsAsistenta | HdsAjutorDistanta, HdsAsistenta | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), antet (StaticText), cod (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), rand_iesire (StaticText), rand_stare (StaticText), tasta_iesire (StaticText), text (ScrollLabel) |  |
| HdsAsistentaAlege | HdsAjutorDistantaAlege, HdsAsistentaAlege | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_blue (StaticText), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (StaticText), text (StaticText) |  |
| HdsAsistentaConcluzii | HdsAjutorDistanta, HdsAsistentaConcluzii | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), antet (StaticText), cod (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), text (ScrollLabel) |  |
| HdsAsistentaSemn | HdsAjutorDistantaSemn, HdsAsistentaSemn | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (StaticText) |  |
| HdsAsistentaTermeni | HdsAjutorDistanta, HdsAsistentaTermeni | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), antet (StaticText), cod (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), text (ScrollLabel) |  |
| HdsBetaAcord | HdsBetaAcord | ScreenPath (StaticText), Title (StaticText), antet (Label), config (_listaDesenata), descriere (Label), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), stare (Label) |  |
| HdsBetaCont | HdsBetaCont | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), lista (MenuList), text (Label) |  |
| HdsBetaContLista | HdsBetaContLista | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), lista (MenuList), text (Label) |  |
| HdsBetaDate | HdsBetaDate | ScreenPath (StaticText), Title (StaticText), config (_listaDesenata), descriere (Label), key_green (Button), key_help (StaticText), key_red (Button), stare (Label) |  |
| HdsBetaMesaj | HdsBetaMesaj | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), stare (Label), text (Label) |  |
| HdsBetaNotaNoua | HdsBetaNotaNoua | ScreenPath (StaticText), Title (StaticText), adresa (Label), antet (Label), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (_listaDesenata), noutati (Label), qr (CanvasSource), rand_accept (Label), titlu_nou (Label) |  |
| HdsBetaNotaText | HdsBetaNotaText | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), text (ScrollLabel) |  |
| HdsBetaPublic | HdsBetaPublic | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), stare (Label), text (Label) |  |
| HdsBetaTester | HdsBetaTester | ScreenPath (StaticText), Title (StaticText), key_green (Button), key_help (StaticText), key_red (Button), lista (_listaDesenata), loc_lista_vizitator (Label) |  |
| HdsBetaText | HdsBetaText | ScreenPath (StaticText), Title (StaticText), adresa (Label), key_help (StaticText), key_red (Button), qr (CanvasSource), text (ScrollLabel) |  |
| HdsBetaTrimise | HdsBetaTrimise | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), lista (MenuList), text (Label) |  |
| HdsBluetooth | HdsBluetooth | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), lista (MenuList), nota (Label), stare (Label), sunet (Label), taste (Label) |  |
| HdsBucheteOrfane | HdsBucheteOrfane | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsButtonSetup | HdsButtonSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), ghid (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| HdsCalibrare | HdsCalibrare | ScreenPath (StaticText), Title (StaticText), install (Label), key_help (StaticText) |  |
| HdsCalitateImagine | HdsCalitateImagineColt, HdsCalitateImagine | ScreenPath (StaticText), Title (StaticText), acum (StaticText), config (ConfigList), descriere (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), nota (StaticText) |  |
| HdsCapturaSalvata | HdsCapturaSalvata | ScreenPath (StaticText), Title (StaticText), bara (Label), detaliu (Label), key_help (StaticText), titlu (Label) |  |
| HdsCapturiGalerie | HdsCapturiGalerie | ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), mare (Pixmap) |  |
| HdsCautaGhid | HdsCautaGhid, HdsGhidGrafic | ScreenPath (StaticText), Title (StaticText), buchet (Label), ceas (Label), data (Label), emDescriere (Label), emOra (Label), emTitlu (Label), eticheta (Label), gol (Label), grila (HdsGrila), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), rigla (HdsRigla), taste (Label) |  |
| HdsCautareCanale | HdsCautareCanale | ScreenPath (StaticText), Title (StaticText), filtre (MenuList), gol (Label), indiciu (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), numar (Label), rezultate (MenuList) |  |
| HdsCautareVocala | HdsCautareVocala | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), stare (Label), taste (Label) |  |
| HdsCautaSetari | HdsCautareCuTaste, HdsCautaSetari | ScreenPath (StaticText), Title (StaticText), cautare (CampText), descriere (Label), gol (Label), indiciu (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), numar (Label), rezultate (MenuList), tastatura (VirtualKeyBoardList) |  |
| HdsCautaSetariAnunt | HdsCautaSetariAnunt | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsCeasPermanent | HdsCeasPermanent | ScreenPath (StaticText), Title (StaticText), ceas (Label), key_help (StaticText) |  |
| HdsCeasPozitie | HdsCeasPozitie | ScreenPath (StaticText), Title (StaticText), ajutor (Label), key_help (StaticText) |  |
| HdsCititor | HdsCititor, Setup | ScreenPath (StaticText), Title (StaticText), VKeyIcon (_iconTastatura), config (ConfigList), description (Label), footnote (Label), key_blue (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| HdsClasamentContributori | HdsClasamentContributori | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), lista (MenuList), nota (Label) |  |
| HdsCompletari | HdsCompletari | ScreenPath (StaticText), Title (StaticText), intro (Label), key_help (StaticText), key_red (Label), lista (MenuList) |  |
| HdsControlere | HdsControlere | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), lista (MenuList), nota (Label), stare (Label), taste (Label) |  |
| HdsCopieImagineScreen | HdsCopieImagineScreen | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| HdsCopieSetariScreen | HdsCopieSetariScreen | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| HdsCrashlogAutoSubmit | HdsCrashlogAutoSubmit | ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList), text (Label) |  |
| HdsCrashlogSetari | HdsCrashlogSetari | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText), text (Label) |  |
| HdsCron | HdsCron | ScreenPath (StaticText), Title (StaticText), help (Label), key_help (StaticText), keys (Label), list (MenuList) |  |
| HdsCulegereTotala | HdsCulegereTotala | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), plan (StaticText), reluare (StaticText) |  |
| HdsCulegereTotalaMers | HdsCulegereTotalaMers | ScreenPath (StaticText), Title (StaticText), detalii (Label), indiciu (Label), key_help (StaticText), stare (Label), titlu (Label) |  |
| HdsDabPrincipal | HdsDabPrincipal, HdsPrincipal | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), stare (Label) |  |
| HdsDabUsbPregatire | HdsDabUsbPregatire | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), pregText (Label), pregTitlu (Label), stickBara (Label), stickNume (Label), stickRand (Label), stickStare (Label), tExit (Label), tOk (Label), titlu (Label) |  |
| HdsDerulare | HdsDerulare | ScreenPath (StaticText), Title (StaticText), bara (ProgressBar), key_help (StaticText) |  |
| HdsDerularePoza | HdsDerularePoza | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), poza (Pixmap) |  |
| HdsDescarcareCautare | HdsDescarcareCautare | ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), key_red (Label), key_yellow (Label), list (List) |  |
| HdsDescarcareCautareTv | HdsDescarcareCautareTv, HdsDescarcareCautare | ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), key_red (Label), key_yellow (Label), list (List) |  |
| HdsDescarcareSetari | HdsDescarcareSetari | ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (Label), footnote (Label), key_help (StaticText), key_red (Label) |  |
| HdsDespreFilm | HdsDespreFilm | ScreenPath (StaticText), Title (StaticText), afis (Pixmap), detalii (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), note (Label), stare (Label), text (ScrollLabel), titlu (Label) |  |
| HdsDiagnosticPornire | HdsDiagnosticPornire, HdsDiagnosticPornireEcran | ScreenPath (StaticText), Title (StaticText), cefaci (StaticText), cod (StaticText), cod_eticheta (StaticText), h_cerut (StaticText), h_citit (StaticText), h_cod (StaticText), key_help (StaticText), mesaj (StaticText), nota (StaticText), qr (CanvasSource), rugaminte (StaticText), software (StaticText), titlu (StaticText) |  |
| HdsDiscCitire | HdsDiscCitire | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| HdsDiscIntrebare | HdsDiscIntrebare | ScreenPath (StaticText), Title (StaticText), detalii (ScrollLabel), intrebare (Label), key_help (StaticText), list (MenuList), nota (Label) |  |
| HdsDishMotor | HdsDishMotor | ScreenPath (StaticText), Title (StaticText), canvas (CanvasSource), curent (StaticText), detaliu (StaticText), key_help (StaticText), plecare (StaticText), ramas (StaticText), tinta (StaticText), titlu (StaticText), viteza (StaticText) |  |
| HdsDishMotorEcran | HdsDishMotorEcran | ScreenPath (StaticText), Title (StaticText), canvas (CanvasSource), curent (StaticText), detaliu (StaticText), key_help (StaticText), plecare (StaticText), ramas (StaticText), tinta (StaticText), titlu (StaticText), viteza (StaticText) |  |
| HdsDublaj | HdsDublaj | ScreenPath (StaticText), Title (StaticText), albastru (Label), config (ConfigList), galben (Label), key_help (StaticText), nota (Label), rosu (Label), stare (Label), verde (Label) |  |
| HdsDvbIAdaugaURL | HdsDvbIAdaugaURL | ScreenPath (StaticText), Title (StaticText), buton_rosu (Button), buton_verde (Button), eroare (Label), eticheta (Label), input (Label), key_help (StaticText) |  |
| HdsDvbIAlegeTara | HdsDvbIAlegeTara | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), list (MenuList), nota (StaticText), titlu (StaticText) |  |
| HdsDvbIAvansat | HdsDvbIAvansat | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (ListaRanduri), stare (StaticText), titlu (StaticText) |  |
| HdsDvbIOprit | HdsDvbIOprit | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), text (StaticText), titlu (StaticText) |  |
| HdsDvbIReloadNow | HdsDvbIReloadNow | ScreenPath (StaticText), Title (StaticText), buton_rosu (Button), key_help (StaticText), stare (Label) |  |
| HdsDvbISetup | HdsDvbISetup | ScreenPath (StaticText), Title (StaticText), detalii (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (ListaRanduri), mesaj (StaticText), rand (StaticText), titlu (StaticText) |  |
| HdsDvbMABRSetup | HdsDvbMABRSetup | ScreenPath (StaticText), Title (StaticText), buton_albastru (Button), buton_galben (Button), buton_rosu (Button), buton_verde (Button), key_help (StaticText), lista (MenuList), sesiuni (Label), sesiuni_label (Label), stare (Label) |  |
| HdsDVDIndisponibil | HdsDVDIndisponibil | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsEcranNegru | HdsEcranNegru | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsEcranNegruFereastra | HdsEcranNegru, HdsEcranNegruFereastra | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsEcranNegruFond | HdsEcranNegruFond | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsEcranPornire | HdsEcranPornire | ScreenPath (StaticText), Title (StaticText), buton_albastru (Label), buton_galben (Label), buton_rosu (Label), buton_verde (Label), chenar (Label), explicatie (Label), key_help (StaticText), pagina (Label), site (Label), stare (Label) |  |
| HdsEcranRadio | HdsEcranRadio | ScreenPath (StaticText), Title (StaticText), bare (CanvasSource), calitateBara (Progress), key_help (StaticText), progres (Progress), semnalBara (Progress) |  |
| HdsEcranRadioOdihna | HdsEcranRadioOdihna | ScreenPath (StaticText), Title (StaticText), bareMici (CanvasSource), key_help (StaticText), odihnaNume (Label), odihnaPiesa (Label) |  |
| HdsEcranRadioSetari | HdsEcranRadioSetari | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| HdsEditorCanale | HdsEditorCanale | ScreenPath (StaticText), Title (StaticText), buchet (MenuList), capBuchet (Label), capSursa (Label), golBuchet (Label), golSursa (Label), indiciu (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), moduri (MenuList), sursa (MenuList) |  |
| HdsEditorCanaleAjutor | HdsEditorCanaleAjutor | ScreenPath (StaticText), Title (StaticText), key_green (Button), key_help (StaticText), key_yellow (Button), text (ScrollLabel) |  |
| HdsEditorCanaleBife | HdsEditorCanaleBife | ScreenPath (StaticText), Title (StaticText), explicatie (Label), gol (Label), indiciu (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) |  |
| HdsEditorCanaleCopii | HdsEditorCanaleCopii | ScreenPath (StaticText), Title (StaticText), explicatie (Label), gol (Label), indiciu (Label), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) |  |
| HdsEditorCanaleDetalii | HdsEditorCanaleDetalii, HdsText | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (ScrollLabel) |  |
| HdsEditorCanaleFiltre | HdsEditorCanaleFiltre | ScreenPath (StaticText), Title (StaticText), indiciu (Label), key_green (Button), key_help (StaticText), key_red (Button), lista (MenuList), numar (Label) |  |
| HdsEditorCanaleFisier | HdsEditorCanaleFisier | ScreenPath (StaticText), Title (StaticText), explicatie (Label), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button) |  |
| HdsEgalizator | HdsEgalizator | ScreenPath (StaticText), Title (StaticText), descriere (StaticText), desen (CanvasSource), detaliu (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), nota (StaticText), stare (StaticText), stare_bine (StaticText), stare_rau (StaticText) |  |
| HdsExtensii | HdsExtensii | ScreenPath (StaticText), Title (StaticText), dDescriere (Label), dEtichete (Label), dIcoana (Pixmap), dIndiciu (Label), dInsigna (Label), dTitlu (Label), dValori (Label), dalaMasura (Label), derulare (componenta), file (MenuList), gol (Label), grila (MenuList), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList), pista (Label), semn (Label), stare (Label) |  |
| HdsExtensiiActiune | HdsExtensiiActiune | ScreenPath (StaticText), Title (StaticText), butoane (MenuList), etichete (Label), icoana (Pixmap), jurnal (MenuList), key_help (StaticText), nota (Label), pista (Label), semn (Label), stare (Label), subtitlu (Label), titlu (Label), valori (Label) |  |
| HdsFilmeSeriale | HdsFilmeSeriale | ScreenPath (StaticText), Title (StaticText), cale (Label), fundal (Pixmap), key_help (StaticText) |  |
| HdsFilmPagina | HdsFilmPagina | ScreenPath (StaticText), Title (StaticText), butoane (MenuList), cale (Label), fundal (Pixmap), key_help (StaticText), poster (Pixmap) |  |
| HdsFontInterfata | HdsFontInterfata | ScreenPath (StaticText), Title (StaticText), descriere (Label), detalii (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), lista (MenuList), stare (Label) |  |
| HdsFonturi | HdsFonturi | ScreenPath (StaticText), Title (StaticText), buton_albastru (Button), buton_galben (Button), buton_rosu (Button), buton_verde (Button), cautare (Label), detalii (Label), key_help (StaticText), lista (MenuList), numar (Label), previzualizare (Label), progres (ProgressBar), stare (Label) |  |
| HdsForum | HdsForum | ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button) |  |
| HdsForumCont | HdsForumCont | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), stare (Label) |  |
| HdsForumMesaj | HdsForumMesaj | ScreenPath (StaticText), Title (StaticText), asteapta (Label), echipa (Label), insigna (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), mare (Pixmap), text (ScrollLabel) |  |
| HdsForumPoza | HdsForumPoza | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), pagina (Label), poza (Pixmap) |  |
| HdsForumScrie | HdsForumScrie | ScreenPath (StaticText), Title (StaticText), eticheta_poze (Label), eticheta_text (Label), info (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), subtitlu (Label), text (Label) |  |
| HdsFundalPro | HdsFundalPro | ScreenPath (StaticText), Title (StaticText), descriere (Label), key_green (Label), key_help (StaticText), key_red (Label), lista (MenuList), mesaj (Label), nota (Label), poza (Pixmap) |  |
| HdsGalerieSigle | HdsGalerieSigle | ScreenPath (StaticText), Title (StaticText), ajutor (Label), autor (Label), fara_poza (Label), key_help (StaticText), lista (MenuList), loc (Label), poza (Pixmap), stare (Label) |  |
| HdsGhidGrafic | HdsGhidGrafic | ScreenPath (StaticText), Title (StaticText), buchet (Label), ceas (Label), data (Label), emDescriere (Label), emOra (Label), emTitlu (Label), eticheta (Label), gol (Label), grila (HdsGrila), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), rigla (HdsRigla), taste (Label) |  |
| HdsGhidInternet | HdsGhidInternet | ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_green (Label), key_help (StaticText), key_menu (Label), key_red (Label), key_yellow (Label), text (Label) |  |
| HdsHbbtvCurat | HdsHbbtvCurat | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsHbbtvIncarcare | HdsHbbtvIncarcare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| HdsHdmiInfo | HdsHdmiInfo | ScreenPath (StaticText), Title (StaticText), actualizat (Label), brut (ScrollLabel), derulare (Label), derulare_cursor (Label), key_blue (Label), key_help (StaticText), key_red (Label) |  |
| HdsImagineOnline | HdsImagineOnline | ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), pas (Label), text (Label) |  |
| HdsImagineOnlineStraine | HdsImagineOnlineStraine | ScreenPath (StaticText), Title (StaticText), key_green (Button), key_help (StaticText), key_red (Button), lista (MenuList), nota (Label) |  |
| HdsIndiciuComenzi | HdsIndiciuComenzi | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| HdsIntrebareEchipa | HdsIntrebareEchipa | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsIpkDosare | HdsIpkDosare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (MenuList), path (Label), status (Label) |  |
| HdsIptv4K | HdsIptv4K | ScreenPath (StaticText), Title (StaticText), bara (ProgressBar), key_green (Button), key_help (StaticText), key_red (Button), lista (ScrollLabel), stare (Label) |  |
| HdsIptvArhiva | HdsIptvArhiva | ScreenPath (StaticText), Title (StaticText), descriere (Label), key_green (Button), key_help (StaticText), lista (MenuList), stare (Label) |  |
| HdsIptvClasic | HdsIptvClasic, HdsGhidGrafic | ScreenPath (StaticText), Title (StaticText), buchet (Label), cadruPC (Label), ceas (Label), data (Label), emDescriere (Label), emOra (Label), emTitlu (Label), eticheta (Label), focus (Label), gol (Label), grila (_Grila), grupe (_Grupe), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), progres (ProgressBar), redat (_Redat), rigla (HdsRigla), taste (Label), vizionat (VideoWindow) |  |
| HdsIptvIncarcare | HdsIptvIncarcarePuncte, HdsIptvIncarcare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsIstoricCanale | HdsIstoricCanale | ScreenPath (StaticText), Title (StaticText), gol (StaticText), hint (StaticText), key_help (StaticText), list (List) |  |
| HdsJurnaleSloturi | HdsJurnaleSloturi | ScreenPath (StaticText), Title (StaticText), cod (StaticText), descriere (StaticText), eticheta_cod (StaticText), eticheta_sloturi (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), rezultat (StaticText), sloturi (StaticText) |  |
| HdsJurnalVersiuni | HdsJurnalVersiuni | ScreenPath (StaticText), Title (StaticText), ajutor (Label), ales (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (Label), key_yellow (StaticText), lista (MenuList), masura (Label), stare (Label) |  |
| HdsKexecInstalare | HdsKexecInstalare | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), nota (StaticText) |  |
| HdsLicente | HdsLicente | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), autor (StaticText), detaliu (StaticText), key_help (StaticText), list (MenuList), rand (StaticText), text (StaticText), titlu (StaticText) |  |
| HdsLicenteText | HdsLicenteText | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), key_help (StaticText), parte (StaticText), text (ScrollLabel), titlu (StaticText) |  |
| HdsLimbiFeedSetup | HdsLimbiFeedSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), key_help (StaticText), taste (StaticText) |  |
| HdsListaAlbastra | HdsListaAlbastra | ScreenPath (StaticText), Title (StaticText), ghid (StaticText), key_blue (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (SelectionList) |  |
| HdsListaComenzi | HdsListaComenzi, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| HdsListaTaste | HdsListaTaste, HdsPornireMultipla | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), nota (StaticText) |  |
| HdsListeImplicite | HdsListeImplicite | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| HdsListeInternet | HdsListeInternet, HdsListeImplicite | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| HdsLnbIntrebare | MessageBox, HdsLnbIntrebare | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsLnbPrevizualizare | HdsLnbPrevizualizare, TextBox | ScreenPath (StaticText), Title (StaticText), key_green (Label), key_help (StaticText), key_red (Label), text (_TextDerulat) |  |
| HdsLocInregistrari | HdsLocInregistrari | ScreenPath (StaticText), Title (StaticText), detaliu (StaticText), key_help (StaticText), list (MenuList), rand (StaticText), text (StaticText), titlu (StaticText) |  |
| HdsLocReteaCautare | HdsLocReteaCautare | ScreenPath (StaticText), Title (StaticText), cum (_Nota), cum_titlu (Label), detalii (_Nota), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), subtitlu (Label), titlu (Label) |  |
| HdsLocReteaEditare | HdsLocReteaEditare | ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (_Nota), footnote (_Nota), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| HdsLocReteaRasfoire | HdsLocReteaRasfoire | ScreenPath (StaticText), Title (StaticText), cum (_Nota), cum_titlu (Label), detalii (_Nota), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), subtitlu (Label), titlu (Label) |  |
| HdsLoculAlegere | HdsLoculAlegere | ScreenPath (StaticText), Title (StaticText), cautare (StaticText), indiciu (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList) |  |
| HdsLoculDeMana | HdsLoculDeMana | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText), nota (StaticText), scris (StaticText) |  |
| HdsLoculEcran | HdsLoculEcran | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), loc (StaticText), mesaj (StaticText), nota (StaticText), optiuni (MenuList), sursa (StaticText) |  |
| HdsLocuriRetea | HdsLocuriRetea | ScreenPath (StaticText), Title (StaticText), cum (_Nota), cum_titlu (Label), detalii (_Nota), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), subtitlu (Label), titlu (Label) |  |
| HdsLogManager | HdsLogManager | ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) |  |
| HdsLogManagerViewLog | HdsLogManagerViewLog | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), text (ScrollLabel) |  |
| HdsMemoryInfo | HdsMemoryInfo, HdsInformatiiTabel | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), text (_TextBrut) |  |
| HdsMeniuEcranPornire | HdsMeniuEcranPornire | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), lista (MenuList) |  |
| HdsMesajMicrofon | HdsMesajMicrofon | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| HdsModSigur | HdsModSigur | ScreenPath (StaticText), Title (StaticText), alegeri (MenuList), descriere (StaticText), explicatie (StaticText), key_help (StaticText), mesaj (StaticText), nota (StaticText), titlu (StaticText) |  |
| HdsModSigurDetalii | HdsModSigurDetalii | ScreenPath (StaticText), Title (StaticText), brut (ScrollLabel), key_blue (StaticText), key_help (StaticText), lista (MenuList), nota (StaticText), titlu (StaticText) |  |
| HdsMontareDiscuri | HdsMontareDiscuri | ScreenPath (StaticText), Title (StaticText), detalii (Label), key_help (StaticText), list (MenuList), nota (Label) |  |
| HdsMotorActiuni | HdsMotorActiuni, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| HdsMotorAlegere | ChoiceBox, HdsMotorAlegere | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| HdsMotorIntrebare | MessageBox, HdsMotorIntrebare | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsMotorLimite | ChoiceBox, HdsMotorLimite | ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| HdsMotorNumar | InputBox, HdsMotorNumar | ScreenPath (StaticText), Title (StaticText), input (Input), key_help (StaticText), text (Label) |  |
| HdsMotorTransponder | HdsMotorTransponder | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_help (StaticText) |  |
| HdsMozaic | HdsMozaic | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), pagina (Label), selectie (Label), taste (Label), titlu (Label), video0 (VideoWindow), video1 (VideoWindow) |  |
| HdsNavigatorWeb | HdsNavigatorEcran, HdsNavigatorWeb | ScreenPath (StaticText), Title (StaticText), jos (StaticText), key_help (StaticText), nota (StaticText), pas (StaticText), titlu (StaticText), umplere (Label) |  |
| HdsNavigatorWebSetari | HdsNavigatorSetari, HdsNavigatorWebSetari | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), key_help (StaticText), nota (StaticText) |  |
| HdsNetworkInfo | HdsNetworkInfo, HdsInformatiiTabel | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), key_yellow (StaticText), qr (CanvasSource), text (_TextBrut) |  |
| HdsNoutatiSateliti | HdsNoutatiSateliti | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (Label), key_help (StaticText), key_red (Label), nota (Label) |  |
| HdsOcrIntrebare | HdsOcrIntrebare | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), key_help (StaticText), list (MenuList), text (StaticText), titlu (StaticText) |  |
| HdsOcrLimbi | HdsOcrLimbi | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), key_help (StaticText), list (MenuList), mesaj (StaticText), rand (StaticText), text (StaticText), titlu (StaticText) |  |
| HdsPanouCautare | HdsPanouCautare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsPanouriPostere | HdsPanouriPostere | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsPanouUnelte | HdsPanouUnelte | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), taste (Label), titlu (Label) |  |
| HdsParteaDoua | HdsParteaDoua | ScreenPath (StaticText), Title (StaticText), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), text (Label) |  |
| HdsPazaModel | HdsDiagnosticPornireEcran, HdsPazaModel | ScreenPath (StaticText), Title (StaticText), cefaci (StaticText), cod (StaticText), cod_eticheta (StaticText), h_cerut (StaticText), h_citit (StaticText), h_cod (StaticText), key_help (StaticText), mesaj (StaticText), nota (StaticText), qr (CanvasSource), rugaminte (StaticText), software (StaticText), titlu (StaticText) |  |
| HdsPazaModelIntrebare | HdsPazaModelIntrebare | ScreenPath (StaticText), Title (StaticText), alegeri (MenuList), eticheta_tehnic (Label), key_help (StaticText), mesaj (StaticText), nota (StaticText), tehnic (StaticText), titlu (StaticText) |  |
| HdsPazaModelRefuz | HdsPazaModelRefuz | ScreenPath (StaticText), Title (StaticText), eticheta_tehnic (Label), key_help (StaticText), mesaj (StaticText), nota (StaticText), tehnic (StaticText), titlu (StaticText) |  |
| HdsPaznic | HdsPaznic | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), stare (StaticText) |  |
| HdsPiconuri | HdsPiconuri | ScreenPath (StaticText), Title (StaticText), detalii (Label), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), list (MenuList), nota (Label), titluSigle (Label) |  |
| HdsPiconuriAlege | HdsPiconuriAlege | ScreenPath (StaticText), Title (StaticText), cale (Label), key_help (StaticText), list (FileList), nota (Label) |  |
| HdsPisteLimbi | HdsPisteLimbi | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), config (ConfigList), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), memorie (StaticText) |  |
| HdsPornireMultipla | HdsPornireMultipla | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), nota (StaticText) |  |
| HdsPornirePC | HdsPornirePC, HdsPornireMultipla | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), nota (StaticText) |  |
| HdsPornireStick | HdsPornireStick | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), nota (StaticText) |  |
| HdsPositionerSetup | HdsPositionerSetup | ScreenPath (StaticText), Title (StaticText), busola (CanvasSource), config (ConfigList), ghid (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), rezultat (StaticText) |  |
| HdsPoster | HdsPoster | ScreenPath (StaticText), Title (StaticText), afis (Pixmap), key_help (StaticText), sigla (Pixmap), sursa (Label) |  |
| HdsPotrivireSubtitrare | HdsPotrivireSubtitrare, QuickSubtitlesConfigMenu | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_help (StaticText), key_red (Label), videofps (Label) |  |
| HdsPozaOprita | HdsPozaOprita | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), poza (Pixmap) |  |
| HdsPregatireTraducere | HdsPregatireTraducere | ScreenPath (StaticText), Title (StaticText), bara (ProgressBar), key_help (StaticText), text (Label) |  |
| HdsProcesor | HdsProcesor | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), despartitor (Label), detaliu (StaticText), e_temp (StaticText), grafic (CanvasSource), istoric (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), legenda (StaticText), nota (StaticText), stare (StaticText), stare_bine (StaticText), titlu_grafic (StaticText), titlu_trepte (StaticText) |  |
| HdsProfilCuloareNume | HdsProfilCuloareNume | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), nume (StaticText) |  |
| HdsQrRapoarte | HdsQrRapoarte | ScreenPath (StaticText), Title (StaticText), key_green (Button), key_help (StaticText), key_red (Button), lista (MenuList), qr (CanvasSource), qr_mare (CanvasSource), text (Label) |  |
| HdsQuadPip | HdsQuadPip | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), stare (Label) |  |
| HdsRadioOnline | HdsRadioOnline | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), pas (Label), progres (ProgressBar), tExit (Label), tOk (Label), text (Label), titlu (Label) |  |
| HdsReceiverInfo | HdsReceiverInfo, HdsInformatiiTabel | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), text (_TextBrut) |  |
| HdsReglajeImagine | HdsReglajeImagine, HdsCalitateImagine | ScreenPath (StaticText), Title (StaticText), acum (StaticText), config (ConfigList), descriere (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), nota (StaticText) |  |
| HdsRepornireRecuperare | MessageBox, HdsRepornireRecuperare | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| HdsReteaPrivata | HdsReteaPrivata | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), qr (QRCode) |  |
| HdsReteaWifiReceptor | HdsReteaWifiReceptor | ScreenPath (StaticText), Title (StaticText), et_nume (Label), et_parola (Label), key_help (StaticText), key_red (Label), qr (QRCode) |  |
| HdsRezolutieTv | HdsRezolutieTv, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| HdsSatbaseContributii | HdsSatbaseContributii | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), qr (CanvasSource), text (ScrollLabel) |  |
| HdsScanareFluxuri | HdsScanareFluxuri, ScanerSatelit | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| HdsScanareOperator | HdsScanareOperator | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), progres (ProgressBar), scan_result (Label), scan_state (Label) |  |
| HdsScreensaverAlegere | HdsScreensaverAlegere | ScreenPath (StaticText), Title (StaticText), descriere (Label), dupa (Label), fara_poza (Label), key_green (StaticText), key_help (StaticText), key_yellow (StaticText), lista (MenuList), poza (Pixmap), stare (Label) |  |
| HdsScrieOsPePc | HdsScrieOsPePc, HdsPornireMultipla | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), nota (StaticText) |  |
| HdsSemnTasta | HdsSemnTasta | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), tasta (Label) |  |
| HdsSerialPagina | HdsSerialPagina | ScreenPath (StaticText), Title (StaticText), cale (Label), episoade (MenuList), fundal (Pixmap), key_help (StaticText), sezoane (MenuList) |  |
| HdsServereMedia | HdsServereMedia | ScreenPath (StaticText), Title (StaticText), descriere (Label), key_green (Label), key_help (StaticText), key_menu (Label), key_red (Label), lista (MenuList), nota (Label) |  |
| HdsServicii | HdsServicii | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), keys (Label), list (MenuList) |  |
| HdsServiciiAlege | HdsServiciiAlege | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), keys (Label), list (MenuList) |  |
| HdsSetupPlugin | HdsSetupPlugin, Setup | ScreenPath (StaticText), Title (StaticText), VKeyIcon (_iconTastatura), config (ConfigList), description (Label), footnote (Label), key_blue (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| HdsSoftwareUpdate | HdsSoftwareUpdate | ScreenPath (StaticText), Title (StaticText), detaliu (ScrollLabel), iesire (ScrollLabel), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) |  |
| HdsSportAzi | HdsSportAzi | ScreenPath (StaticText), Title (StaticText), detalii (Label), key_help (StaticText), key_red (Label), key_yellow (Label), lista (MenuList) |  |
| HdsSsvBaza | HdsSsvBaza | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsSsvCalendar | HdsSsvCalendar | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsSsvCeas | HdsSsvCeas | ScreenPath (StaticText), Title (StaticText), data (Label), key_help (StaticText), linie (Label), ora (Label), secunde (Label) |  |
| HdsSsvCer | HdsSsvCer | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), luna (Pixmap) |  |
| HdsSsvGalerie | HdsSsvGalerie | ScreenPath (StaticText), Title (StaticText), banda (Label), key_help (StaticText), poza (Pixmap) |  |
| HdsSsvMozaic | HdsSsvMozaic | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsSsvReceptor | HdsSsvReceptor | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsSsvSigla | HdsSsvSigla | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), nume (Label), ora (Label), sigla (Pixmap) |  |
| HdsSsvStiri | HdsSsvStiri | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsSsvUrmeaza | HdsSsvUrmeaza | ScreenPath (StaticText), Title (StaticText), bara (Label), baraFundal (Label), key_help (StaticText), sigla (Pixmap) |  |
| HdsSsvVremea | HdsSsvVremea | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsStartWizard | HdsStartWizard | BoxInfo (Label), FeatureText (ScrollLabel), FeatureTitle (Label), HelpDesc (Label), HelpTitle (Label), ScreenPath (StaticText), StepCounter (Label), StepDesc (Label), StepTitle (Label), Title (StaticText), config (ConfigList), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), rc (Pixmap), rc_glow_colors (Pixmap), rc_glow_dpad (Pixmap), rc_glow_ok (Pixmap) |  |
| HdsStickReceptorPC | HdsStickReceptorPC, HdsPornireMultipla | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), lista (MenuList), nota (StaticText) |  |
| HdsStorageInfo | HdsStorageInfo, HdsInformatiiTabel | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), text (_TextBrut) |  |
| HdsSubtitrariAspect | HdsSubtitrariAspect | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), config (ConfigList), fundal_deschis (Label), fundal_mediu (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), proba (ProbaSubtitrare) |  |
| HdsSursaDescarcare | HdsSursaDescarcare, HdsExtensiiActiune | ScreenPath (StaticText), Title (StaticText), butoane (MenuList), etichete (Label), icoana (Pixmap), jurnal (MenuList), key_help (StaticText), nota (Label), pista (Label), semn (Label), stare (Label), subtitlu (Label), titlu (Label), valori (Label) |  |
| HdsT2miPrincipal | HdsT2miPrincipal, HdsPrincipal | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (MenuList), stare (Label) |  |
| HdsTailscale | HdsTailscale, HdsReteaPrivata | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), qr (QRCode) |  |
| HdsTaskListScreen | HdsTaskListScreen | ScreenPath (StaticText), Title (StaticText), key_green (Button), key_help (StaticText), key_red (Button), tasklist (MenuList) |  |
| HdsTelecomandaIR | HdsTelecomandaIR | ScreenPath (StaticText), Title (StaticText), config (ConfigList), help (Label), key_green (Label), key_help (StaticText), key_red (Label) |  |
| HdsTelecomenzi | HdsTelecomenzi | ScreenPath (StaticText), Title (StaticText), ajutor (Label), aprinse (CanvasSource), detalii (Label), istoric (Label), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), lista (MenuList), mare (Label), telecomanda (Pixmap), titlu (Label) |  |
| HdsTeletext | HdsTeletext | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), mesaj (Label), pagina (PaginaTeletext) |  |
| HdsTemaInterfata | HdsTemaInterfata | ScreenPath (StaticText), Title (StaticText), indiciu (Label), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), mesaj (Label), nota (Label), subtitlu (Label) |  |
| HdsTextIesire | HdsTextIesire | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| HdsTraducereInstructiuni | HdsTraducereInstructiuni | ScreenPath (StaticText), Title (StaticText), jos (StaticText), key_help (StaticText), qr (CanvasSource), qr_text (StaticText), text (ScrollLabel) |  |
| HdsTraducereSubtitrari | HdsTraducereSubtitrari | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), config (ConfigList), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), proba (ProbaSubtitrare) |  |
| HdsTraducereTelefon | HdsTraducereTelefon | ScreenPath (StaticText), Title (StaticText), adresa (StaticText), jos (StaticText), key_help (StaticText), pasi (StaticText), qr (CanvasSource), stare (StaticText) |  |
| HdsTransmisie | HdsTransmisie | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), stare (StaticText) |  |
| HdsTunerInfo | HdsTunerInfo, HdsInformatiiTabel | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), text (_TextBrut) |  |
| HdsUltimaImagineEcran | HdsUltimaImagineEcran | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), poza (Pixmap) |  |
| HdsVodPlayer | MoviePlayer, HdsVodPlayer | HdsEcranNegruActions (HartaEcranNegru), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsVorbire | HdsVorbire | ScreenPath (StaticText), Title (StaticText), adresa (StaticText), ajutor (StaticText), config (ConfigList), jos (StaticText), key_blue (StaticText), key_exit (StaticText), key_green (StaticText), key_help (StaticText), key_yellow (StaticText), qr (CanvasSource), stare (StaticText) |  |
| HdsVpn | HdsVpn | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), detalii (StaticText), key_green (StaticText), key_help (StaticText), key_yellow (StaticText), list (MenuList), mesaj (StaticText), rand (StaticText), titlu (StaticText) |  |
| HdsVpnFurnizor | HdsVpnFurnizor | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), key_green (StaticText), key_help (StaticText), list (MenuList), mesaj (StaticText), rand (StaticText), stare (StaticText), titlu (StaticText) |  |
| HdsVpnNord | HdsVpnNord | ScreenPath (StaticText), Title (StaticText), help (Label), key_help (StaticText), list (MenuList), status (Label) |  |
| HdsVremea | HdsVremea | ScreenPath (StaticText), Title (StaticText), key_blue (Label), key_help (StaticText), key_red (Label), key_yellow (Label), lista (MenuList), oras (MenuList), pictograma (Pixmap) |  |
| HdsVremeaOsd | HdsVremeaOsd | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), pictograma (Pixmap) |  |
| HdsWebControlSetup | HdsWebControlSetup | ScreenPath (StaticText), Title (StaticText), aplicatii (StaticText), browsere (StaticText), config (ConfigList), ghid (StaticText), jeton (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| HdsWebTelefon | HdsWebTelefon | ScreenPath (StaticText), Title (StaticText), adresa (StaticText), jos (StaticText), key_help (StaticText), pasi (StaticText), qr (CanvasSource), stare (StaticText) |  |
| HdsWifiCanaleScreen | HdsWifiCanaleScreen | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (ScrollLabel), rec_canal (Label), rec_text (ScrollLabel), rec_titlu (Label), retele (Label), subtitlu (Label), titlu (Label) |  |
| HdsYouTube | HdsYouTube | ScreenPath (StaticText), Title (StaticText), cont_icon (CanvasSource), derulare (componenta), detalii (StaticText), grila (MenuList), key_help (StaticText), lista (MenuList), poza (Pixmap) |  |
| HdsYouTubeFond | HdsYouTubeFond | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| HdsYouTubeGoogle | HdsYouTubeGoogle | ScreenPath (StaticText), Title (StaticText), code (Label), key_blue (Label), key_green (Label), key_help (StaticText), key_yellow (Label), qr (CanvasSource), text (Label) |  |
| HdsYouTubeRedare | HdsYouTubeRedare | ScreenPath (StaticText), Title (StaticText), date (StaticText), key_help (StaticText), progres (ProgressBar), rand (MenuList), titlu (StaticText), u_poza (Pixmap) |  |
| HdsZeroTier | HdsZeroTier, HdsReteaPrivata | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), qr (QRCode) |  |
| HelpMenu | HelpMenu | ScreenPath (StaticText), Title (StaticText), arrowdown (MovingPixmap), arrowdown2 (MovingPixmap), arrowup (MovingPixmap), arrowup2 (MovingPixmap), key_help (StaticText), list (HelpMenuList), long_key (Label), rc (MultiPixmap) |  |
| InfoBar | InfoBar | ExtensionsAvailable (Boolean), HbbtvApplication (HbbtvApplication), HdsEcranNegruActions (HartaEcranNegru), RecordingPossible (Boolean), ScreenPath (StaticText), ShowAudioOnYellow (Boolean), ShowRecordOnRed (Boolean), ShowTimeshiftOnYellow (Boolean), Title (StaticText), key_help (StaticText) |  |
| InfoBarMoviePlayerSummary | InfoBarMoviePlayerSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| InfoBarSummary | InfoBarSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| InformationBase | HdsInformatiiTabel, InformationBase | HintText (Label), ScreenPath (StaticText), Title (StaticText), coloana1 (MenuList), coloana2 (MenuList), derulare (Label), derulare_cursor (Label), despartitor (Label), key_blue (Label), key_help (StaticText), key_red (Label), text (_TextBrut) |  |
| InputBox | InputBox | ScreenPath (StaticText), Title (StaticText), input (Input), key_help (StaticText), text (Label) |  |
| InputDeviceSelection | InputDeviceSelection | ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (List) |  |
| InputDeviceSetup | InputDeviceSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| IntrebareAltaImagine | MessageBox, IntrebareAltaImagine | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| IntrebareCititoare | IntrebareCititoare | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| Ipkg | Ipkg | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| IptvAlege | IptvAlege | ScreenPath (StaticText), Title (StaticText), ghid (Label), key_green (Button), key_help (StaticText), key_red (Button), lista (MenuList) |  |
| IptvBucheteExistente | IptvBucheteExistente | ScreenPath (StaticText), Title (StaticText), ghid (Label), key_help (StaticText), key_red (Button), lista (MenuList) |  |
| IptvCont | IptvCont | ScreenPath (StaticText), Title (StaticText), ghid (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) |  |
| IptvDateAcces | IptvDateAcces | ScreenPath (StaticText), Title (StaticText), config (ConfigList), ghid (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (Label), mac_vechi (Label), stare (Label) |  |
| IptvDespre | IptvDespre | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), text (ScrollLabel) |  |
| IptvFisierStalker | IptvFisierStalker | ScreenPath (StaticText), Title (StaticText), ghid (Label), key_green (Button), key_help (StaticText), key_red (Button), lista (FileList) |  |
| IptvGrupe | IptvGrupe | ScreenPath (StaticText), Title (StaticText), ghid (Label), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (SelectionList) |  |
| IptvImportStalker | IptvImportStalker | ScreenPath (StaticText), Title (StaticText), key_green (Button), key_help (StaticText), key_red (Button), text (ScrollLabel) |  |
| IptvOptiuni | IptvOptiuni | ScreenPath (StaticText), Title (StaticText), config (ConfigList), ghid (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), stare (Label) |  |
| IptvPreluare | IptvPreluare | ScreenPath (StaticText), Title (StaticText), config (ConfigList), ghid (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (Button), stare (Label) |  |
| IptvSetup | IptvSetup | ScreenPath (StaticText), Title (StaticText), ghid (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) |  |
| IptvTextSerial | IptvTextSerial | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), text (ScrollLabel) |  |
| JobView | JobView | ScreenPath (StaticText), Title (StaticText), backgroundable (Boolean), cancelable (Boolean), config (ConfigList), finished (Boolean), job_name (StaticText), job_progress (Progress), job_status (StaticText), job_task (StaticText), key_blue (StaticText), key_help (StaticText), summary_job_name (StaticText), summary_job_progress (Progress), summary_job_task (StaticText) |  |
| LanguageSelection | LanguageSelection | ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), languages (List) |  |
| LanguageWizard | LanguageWizard | ScreenPath (StaticText), Title (StaticText), arrowdown (MovingPixmap), arrowdown2 (MovingPixmap), arrowup (MovingPixmap), arrowup2 (MovingPixmap), description (Label), key_help (StaticText), languages (List), rc (MultiPixmap), text (Label), wizard (Pixmap) |  |
| ListaAlegerilor | ListaAlegerilor, ChoiceBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), list (ChoiceList), summary_list (StaticText), text (Label) |  |
| ListaBuchet | HdsListaCanaleSimpla, SimpleChannelSelection, ListaBuchet | Event (ServiceEvent), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), hdsAcumEticheta (StaticText), hdsAcumNume (StaticText), hdsDespreAles (StaticText), hdsDespreAles2 (StaticText), hdsFavMesaj (StaticText), hdsFavTasta (StaticText), hdsFelAles (StaticText), hdsListaGoala (StaticText), hdsTpAles (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), list (ServiceList), screen_path (StaticText) |  |
| ListaGoala | ListaGoala | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| LocationBox | LocationBox | ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), red (Pixmap), target (Label), text (Label), textbook (Label), yellow (Pixmap) |  |
| LogInfo | LogInfo | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (Button), text (ScrollLabel) |  |
| MainMenu | Menu, MainMenu, MenuDale, MenuColoane, menu_, _dale, _coloane | ScreenPath (StaticText), Title (StaticText), coloana_urm (List), dala_aleasa (StaticText), dala_bara (Slider), dala_cale (Label), dala_cifre (StaticText), dala_descriere (StaticText), dala_exit (StaticText), dala_galben (StaticText), dala_jos (StaticText), dala_masura (Label), dala_ok (StaticText), dala_pozitie (StaticText), dala_sageata_jos (Pixmap), dala_sageata_sus (Pixmap), dala_sus (StaticText), dala_t_cifre (StaticText), dala_t_exit (StaticText), dala_t_ok (StaticText), dala_t_text (StaticText), dala_text (StaticText), key_help (StaticText), meniu_semnal_titlu (StaticText), meniu_urmatoarea (StaticText), menu (List), ruta (StaticText), title (StaticText), titlu_curent (StaticText), titlu_urm (StaticText) |  |
| Menu | MenuDale, MenuColoane, Menu, menu_, _dale, _coloane | ScreenPath (StaticText), Title (StaticText), coloana_urm (List), dala_aleasa (StaticText), dala_bara (Slider), dala_cale (Label), dala_cifre (StaticText), dala_descriere (StaticText), dala_exit (StaticText), dala_galben (StaticText), dala_jos (StaticText), dala_masura (Label), dala_ok (StaticText), dala_pozitie (StaticText), dala_sageata_jos (Pixmap), dala_sageata_sus (Pixmap), dala_sus (StaticText), dala_t_cifre (StaticText), dala_t_exit (StaticText), dala_t_ok (StaticText), dala_t_text (StaticText), dala_text (StaticText), key_help (StaticText), meniu_semnal_titlu (StaticText), meniu_urmatoarea (StaticText), menu (List), ruta (StaticText), title (StaticText), titlu_curent (StaticText), titlu_urm (StaticText) |  |
| MenuDaleSummary | MenuDaleSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| MenuSummary | MenuSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| MessageBox | MessageBox | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| MinuteInput | MinuteInput | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), minutes (Input) |  |
| MMIDialog | MMIDialog | ScreenPath (StaticText), Title (StaticText), bottom (Label), entries (ConfigList), key_help (StaticText), subtitle (Label), title (Label) |  |
| ModeQuestion | ModeQuestion, MessageBox | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| MovieContextMenu | MovieContextMenu | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), menu (MenuList) |  |
| MovieLocationBox | LocationBox, MovieLocationBox | ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), red (Pixmap), target (Label), text (Label), textbook (Label), yellow (Pixmap) |  |
| MoviePlayer | MoviePlayer | HdsEcranNegruActions (HartaEcranNegru), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| MovieSelection | MovieSelection | DescriptionBorder (Pixmap), Event (ServiceEvent), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), freeDiskSpace (DiskInfo), hdsDetalii (Label), hdsNume (Label), hdsTpAles (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), list (MovieList), waitingtext (Label) |  |
| Mute | MuteMijloc, MuteSusCentrat, Mute | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| NameserverSetup | NameserverSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), introduction (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| NetworkAdapterSelection | NetworkAdapterSelection | ScreenPath (StaticText), Title (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (List) |  |
| NetworkAdapterTest | NetworkAdapterTest | Adapter (MultiColorLabel), AdapterInfo (MultiPixmap), AdapterInfo_OK (Pixmap), AdapterInfo_Text (MultiColorLabel), Adaptertext (MultiColorLabel), DNS (MultiColorLabel), DNSInfo (MultiPixmap), DNSInfo_Check (MultiPixmap), DNSInfo_Text (MultiColorLabel), DNStext (MultiColorLabel), Dhcp (MultiColorLabel), DhcpInfo (MultiPixmap), DhcpInfo_Check (MultiPixmap), DhcpInfo_Text (MultiColorLabel), Dhcptext (MultiColorLabel), EditSettingsButton (MultiPixmap), EditSettings_Text (MultiColorLabel), IP (MultiColorLabel), IPInfo (MultiPixmap), IPInfo_Check (MultiPixmap), IPInfo_Text (MultiColorLabel), IPtext (MultiColorLabel), InfoText (Label), InfoTextBorder (Pixmap), Network (MultiColorLabel), NetworkInfo (MultiPixmap), NetworkInfo_Check (MultiPixmap), NetworkInfo_Text (MultiColorLabel), Networktext (MultiColorLabel), ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| NetworkOverview | NetworkOverview | ScreenPath (StaticText), Title (StaticText), adapterList (List), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_info (StaticText), key_menu (StaticText), key_red (StaticText), key_yellow (StaticText), list (List), savedLabel (StaticText), savedList (List) |  |
| NimSelection | NimSelection | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), nimlist (List) |  |
| NimSetup | NimSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| NumberZap | NumberZap | ScreenPath (StaticText), Title (StaticText), channel (Label), key_help (StaticText), number (Label), servicename (Label), servicenumber (Label) |  |
| NumericalTextInputHelpDialog | NumericalTextInputHelpDialog | ScreenPath (StaticText), Title (StaticText), help1 (Label), help2 (Label), key_help (StaticText) |  |
| Ocupat | Ocupat | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) |  |
| OSDCalibration | HdsMarginiEcran, OSDCalibration | ScreenPath (StaticText), Title (StaticText), ajutor (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), latura (Label), stare (Label), valori (Label), zona_text (Label) |  |
| PanouTraducere | PanouTraducere | ScreenPath (StaticText), Title (StaticText), indiciu (Label), key_help (StaticText), panou (Label) |  |
| ParentalControlBouquetEditor | ParentalControlEditor, ParentalControlBouquetEditor | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| ParentalControlChangePin | ParentalControlChangePin, Setup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| ParentalControlEditor | ParentalControlEditor | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| ParentalControlSetup | ParentalControlSetup, Setup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| PictureInPicture | PictureInPicture | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), video (VideoWindow) |  |
| PinguServiceInfo | PinguServiceInfo, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| PinInput | PinInput | ScreenPath (StaticText), Title (StaticText), input (Input), key_help (StaticText), service (Label), text (Label), tries (Label) |  |
| PiPSetup | PiPSetup | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| PluginBrowser | PluginBrowser, HdsExtensii | ScreenPath (StaticText), Title (StaticText), dDescriere (Label), dEtichete (Label), dIcoana (Pixmap), dIndiciu (Label), dInsigna (Label), dTitlu (Label), dValori (Label), dalaMasura (Label), derulare (componenta), file (MenuList), gol (Label), grila (MenuList), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList), pista (Label), semn (Label), stare (Label) |  |
| PluginBrowserSummary | PluginBrowserSummary, ScreenSummary | ScreenPath (StaticText), Title (StaticText), entry (StaticText), key_help (StaticText), value (StaticText) |  |
| PluginDownloadBrowser | PluginDownloadBrowser, HdsExtensii | ScreenPath (StaticText), Title (StaticText), dDescriere (Label), dEtichete (Label), dIcoana (Pixmap), dIndiciu (Label), dInsigna (Label), dTitlu (Label), dValori (Label), dalaMasura (Label), derulare (componenta), file (MenuList), gol (Label), grila (MenuList), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList), pista (Label), semn (Label), stare (Label) |  |
| PostereLista | PostereLista | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| Preluat | Preluat | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) |  |
| Preluat | Preluat | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) |  |
| Previzualizare | InfoBar, Previzualizare | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| ProcessingScreen | Processing, ProcessingScreen | ScreenPath (StaticText), Title (StaticText), description (Label), key_help (StaticText), progress (ProgressBar) |  |
| Prognoza | Prognoza | ScreenPath (StaticText), Title (StaticText), conditii (Label), key_help (StaticText) |  |
| PumServiceInfos | PumServiceInfos, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| PVRState | PVRState | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), state (Label) |  |
| qatServiceInfoEX | qatServiceInfoEX, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| QuickSubtitlesConfigMenu | HdsSubtitrariAspect, QuickSubtitlesConfigMenu | ScreenPath (StaticText), Title (StaticText), ajutor (StaticText), config (ConfigList), fundal_deschis (Label), fundal_mediu (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), proba (ProbaSubtitrare) |  |
| QuitMainloopScreen | QuitMainloopScreen | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (Label) |  |
| RadioInfoBar | RadioInfoBar | RdsDecoder (RdsDecoder), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| RassInteractive | RassInteractive | Marker (Label), ScreenPath (StaticText), Title (StaticText), key_help (StaticText), subpages_1 (Pixmap), subpages_2 (Pixmap), subpages_3 (Pixmap), subpages_4 (Pixmap), subpages_5 (Pixmap), subpages_6 (Pixmap), subpages_7 (Pixmap), subpages_8 (Pixmap), subpages_9 (Pixmap) |  |
| RdsInfoDisplay | RdsInfoDisplay | DabImage (Pixmap), RadioText (Label), RassLogo (Pixmap), RtpText (Label), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| RecordPathsSettings | RecordPathsSettings | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| Satfinder | Satfinder | Frontend (SursaSemnal), ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (Label), header (Label), instrument (CanvasSource), key_blue (Label), key_green (Label), key_help (StaticText), key_red (Label), key_yellow (Label), onid (StaticText), onidtext (StaticText), pos (StaticText), postext (StaticText), tsid (StaticText), tsidtext (StaticText) |  |
| ScanerAtsc | ScanerAtsc, ScanerTerestru | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| ScanerCablu | ScanerCablu | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| ScanerMaiMultiSateliti | ScanerMaiMultiSateliti, ScanSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), introduction (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| ScanerOarba | ScanerOarba | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), oarba_loc (Label), preview (Label), stare (Label) |  |
| ScanerOarbaAvansata | ScanerOarbaAvansata | ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (Label), key_help (StaticText) |  |
| ScanerSatelit | ScanerSatelit | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| ScanerTerestru | ScanerTerestru | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) |  |
| ScanSetup | ScanSetup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), introduction (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| Scart | Scart | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| ScreenSaver | ScreenSaver, Screensaver | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), picture (Pixmap) |  |
| ScreenSummary | ScreenSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| SecondInfoBar | HdsSecondInfoBarFereastra, SecondInfoBar | FullDescription (ScrollLabel), HdsAfisajActions (_HartaTacuta), ScreenPath (StaticText), Title (StaticText), channel (Label), epg_description (ScrollLabel), hdsEpgText (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| ServiceInfo | ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| ServiceInfoEX | ServiceInfoEX, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| ServiceScan | ServiceScan | FrontendInfo (FrontendInfo), ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), network (Label), pass (Label), scan (CScan), scan_activity (Label), scan_box_place (Label), scan_eta (Label), scan_hint_ok (Label), scan_network_card (Label), scan_network_facts (Label), scan_network_heading (Label), scan_network_hint (Label), scan_network_name (Label), scan_place (Label), scan_progress (ProgressBar), scan_result (Label), scan_signal (Label), scan_state (Label), scan_transponders (Label), servicelist (FIFOList), transponder (Label) |  |
| ServiceScanSummary | ServiceScanSummary | ScreenPath (StaticText), Service (Label), Title (Label), key_help (StaticText), scan_progress (ProgressBar) |  |
| SessionGlobals | SessionGlobals | CurrentService (CurrentService), CurrentTime (Clock), Event_Next (EventInfo), Event_Now (EventInfo), FrontendInfo (FrontendInfo), FrontendStatus (FrontendStatus), MSNWeather (source), OAWeather (OAWeather), RecordState (RecordState), ScreenPath (StaticText), Standby (Boolean), Title (StaticText), TunerInfo (TunerInfo), VideoPicture (Source), XWeather (XWeather), furyFrontendInfo (FrontendInfo), key_help (StaticText) |  |
| Setup | Setup | ScreenPath (StaticText), Title (StaticText), VKeyIcon (_iconTastatura), config (ConfigList), description (Label), footnote (Label), key_blue (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| SetupSummary | SetupSummary | ScreenPath (StaticText), SetupEntry (StaticText), SetupTitle (StaticText), SetupValue (StaticText), Title (StaticText), entry (StaticText), key_help (StaticText), value (StaticText) |  |
| SimpleChannelSelection | HdsListaCanaleSimpla, SimpleChannelSelection | Event (ServiceEvent), ScreenPath (StaticText), Service (ServiceEvent), ServiceEvent (ServiceEvent), Title (StaticText), hdsAcumEticheta (StaticText), hdsAcumNume (StaticText), hdsDespreAles (StaticText), hdsDespreAles2 (StaticText), hdsFavMesaj (StaticText), hdsFavTasta (StaticText), hdsFelAles (StaticText), hdsListaGoala (StaticText), hdsTpAles (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_text (StaticText), key_yellow (Button), list (ServiceList), screen_path (StaticText) |  |
| SimpleSummary | SimpleSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| SleepTimerEdit | HdsSleepTimerEditRapid, SleepTimerEdit | ScreenPath (StaticText), Title (StaticText), aftertext (Label), current_status (Label), durate (MenuList), indicatii (Label), input (Input), key_help (StaticText), pretext (Label) |  |
| Standby | Standby | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| StandbySummary | StandbySummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| StareSemnal | StareSemnal, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| SubservicesQuickzap | SubservicesQuickzap | CurrentSubserviceNumber (Label), ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| SubtitleDisplay | SubtitleDisplay | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), subtitles (Label) |  |
| SubtitleSelection | AudioSelection, SubtitleSelection | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_blue (Boolean), key_green (Boolean), key_help (StaticText), key_red (Boolean), key_yellow (Boolean), streams (List) |  |
| SwapManager | SwapManager | ScreenPath (StaticText), Title (StaticText), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList), stare (Label) |  |
| TagEditor | TagEditor | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), tags (SelectionList) |  |
| TastaturaScaner | HdsTastaturaScaner, VirtualKeyBoard, TastaturaScaner, HdsVirtualKeyBoardNou | ScreenPath (StaticText), Title (StaticText), country (StaticText), header (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), language (Label), locale (Label), prompt (Label), text (CampText) |  |
| TempFanControl | TempFanControl | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| TextBox | TextBox | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) |  |
| Time | Time | ScreenPath (StaticText), Title (StaticText), config (ConfigList), current_time (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), stare (StaticText) |  |
| TimeDateInput | TimeDateInput | ScreenPath (StaticText), Title (StaticText), cancel (Pixmap), canceltext (Label), config (ConfigList), key_help (StaticText), ok (Pixmap), oktext (Label) |  |
| TimerEditList | TimerEditList | ScreenPath (StaticText), Title (StaticText), detalii (StaticText), key_blue (tasta), key_green (tasta), key_help (StaticText), key_red (tasta), key_yellow (tasta), lista_goala (StaticText), loc (StaticText), loc_detaliu (StaticText), loc_problema (StaticText), timerlist (TimerList) |  |
| TimerEntry | TimerEntry | ScreenPath (StaticText), Title (StaticText), cancel (Pixmap), canceltext (Label), config (ConfigList), description (StaticText), footnote (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), ok (Pixmap), oktext (Label), status (StaticText) |  |
| TimerLog | TimerLog | ScreenPath (StaticText), Title (StaticText), key_blue (tasta), key_green (tasta), key_help (StaticText), key_red (tasta), key_yellow (tasta), logentry (Label), loglist (MenuList), original (StaticText) |  |
| TimerSanityConflict | TimerSanityConflict | ScreenPath (StaticText), Title (StaticText), eticheta_alte (StaticText), eticheta_noua (StaticText), explicatie (StaticText), key_blue (tasta), key_green (tasta), key_help (StaticText), key_red (tasta), key_yellow (tasta), list (MenuList), timer1 (TimerList), timer2 (TimerList) |  |
| TimerSelection | TimerSelection | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), timerlist (TimerList) |  |
| TimeshiftLocationBox | LocationBox, TimeshiftLocationBox | ScreenPath (StaticText), Title (StaticText), blue (Pixmap), booklist (MenuList), filelist (FileList), green (Pixmap), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), red (Pixmap), target (Label), text (Label), textbook (Label), yellow (Pixmap) |  |
| TimeshiftState | TimeshiftState | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), state (Label) |  |
| TranslationInfo | TranslationInfo | ScreenPath (StaticText), Title (StaticText), TranslationInfo (StaticText), TranslatorName (StaticText), key_help (StaticText), key_red (StaticText) |  |
| TryQuitMainloop | MessageBox, TryQuitMainloop | ErrorPixmap (Pixmap), InfoPixmap (Pixmap), QuestionPixmap (Pixmap), ScreenPath (StaticText), Text (StaticText), Title (StaticText), WarningPixmap (Pixmap), galbenActions (_HartaPagini), indiciu (_PiesaTema), indiciuGalben (_PiesaTema), key_help (StaticText), list (MenuList), paginiText (_HartaPagini), secunde (StaticText), selectedChoice (StaticText), tastaGalbena (_PiesaTema), tastaOk (_PiesaTema), text (TextMesaj) |  |
| UnhandledKey | UnhandledKey | ScreenPath (StaticText), Title (StaticText), UnhandledKeyPixmap (Pixmap), UnhandledKeyText (Label), key_help (StaticText) |  |
| VideoSetup | VideoSetup, Setup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), description (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) |  |
| VirtualKeyBoard | HdsVirtualKeyBoardNou, VirtualKeyBoard | ScreenPath (StaticText), Title (StaticText), country (StaticText), header (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), language (Label), locale (Label), prompt (Label), text (CampText) |  |
| Volume | VolumeMijloc, VolumeSusCentrat, Volume | ScreenPath (StaticText), Title (StaticText), VolumeText (Label), key_help (StaticText) |  |
| VServiceInfo | VServiceInfo, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| Wizard | Wizard | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_help (StaticText), list (List), step (Label), stepslider (Slider), text (Label) |  |
| WizardLanguage | WizardLanguage | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_help (StaticText), languagetext (Label), list (List), step (Label), stepslider (Slider), text (Label) |  |
| WizardSummary | WizardSummary | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text (StaticText) |  |
| WlanConnectScreen | WlanConnectScreen | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (StaticText), text (StaticText) |  |
| WlanScanScreen | WlanScanScreen | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), list (MenuList), status (StaticText) |  |
| WlanStatusScreen | WlanStatusScreen | ScreenPath (StaticText), Title (StaticText), info (StaticText), key_help (StaticText), key_red (StaticText) |  |
| XionHDFServiceInfo | XionHDFServiceInfo, ServiceInfo, ServiceInfoSimple | ScreenPath (StaticText), Title (StaticText), blue (Label), green (Label), infolist (ServiceInfoList), key_help (StaticText), red (Label), yellow (Label) |  |
| YouTubeSecondInfoBar | YouTubeSecondInfoBar, HdsSecondInfoBarFereastra | FullDescription (ScrollLabel), HdsAfisajActions (_HartaTacuta), ScreenPath (StaticText), Title (StaticText), channel (Label), epg_description (ScrollLabel), hdsEpgText (ScrollLabel), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText) |  |
| HbbTVWindow | HbbTVWindow | ScreenPath (StaticText), Title (StaticText), key_help (StaticText) | Extensions/HbbTV |
| HdsCutListEditor | HdsCutListEditor | ScreenPath (StaticText), Title (StaticText), detaliu (Label), key_blue (Button), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) | Extensions/HdsCutListEditor |
| FileManager | FileManager | ScreenPath (StaticText), Title (StaticText), files (MenuList), key_help (StaticText), keys (Label) | Extensions/HdsFisiere |
| HdsImportSetariScreen | HdsImportSetariScreen | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), lista (List), preview (Label), stare (Label) | Extensions/HdsImportSetari |
| HdsNavigatorEcran | HdsNavigatorEcran | ScreenPath (StaticText), Title (StaticText), jos (StaticText), key_help (StaticText), nota (StaticText), pas (StaticText), titlu (StaticText), umplere (Label) | Extensions/HdsNavigator |
| HdsNavigatorFavorite | HdsNavigatorFavorite | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), lista (MenuList), nota (StaticText) | Extensions/HdsNavigator |
| HdsNavigatorRezerva | HdsNavigatorRezerva | ScreenPath (StaticText), Title (StaticText), adresa (StaticText), jos (StaticText), key_help (StaticText), motiv (StaticText), pasi (StaticText), qr (CanvasSource), titlu (StaticText) | Extensions/HdsNavigator |
| HdsNavigatorSetari | HdsNavigatorSetari | ScreenPath (StaticText), Title (StaticText), config (ConfigList), descriere (StaticText), key_help (StaticText), nota (StaticText) | Extensions/HdsNavigator |
| TastaturaParola | VirtualKeyBoard, TastaturaParola, HdsVirtualKeyBoardNou | ScreenPath (StaticText), Title (StaticText), country (StaticText), header (Label), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), language (Label), locale (Label), prompt (Label), text (CampText) | Extensions/HdsNavigator |
| Actualizare | Actualizare | ScreenPath (StaticText), Title (StaticText), detaliu (ScrollLabel), iesire (ScrollLabel), key_green (Button), key_help (StaticText), key_red (Button), key_yellow (Button), lista (MenuList) | Extensions/HdsWebControl |
| BucheteResource | BucheteResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| CopieResource | CopieResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| CopiiResource | CopiiResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| DeschideResource | DeschideResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| DetaliiResource | DetaliiResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| ExportResource | ExportResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| FiltreResource | FiltreResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| ImportAplicaResource | ImportAplicaResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| ImportResource | ImportResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| InchideResource | InchideResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| IntoarceResource | IntoarceResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| IntrariResource | IntrariResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| OpResource | OpResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| SalveazaResource | SalveazaResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| SatelitiOpResource | SatelitiOpResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| SatelitiResource | SatelitiResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| SchimbariResource | SchimbariResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| ServiciiResource | ServiciiResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| SiglaResource | SiglaResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| StareResource | StareResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| TransponderResource | TransponderResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| UnelteResource | UnelteResource | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), masura (Label) | Extensions/HdsWebControl |
| DirectoryBrowser | MediaPlayerDirectoryBrowser, FileBrowser, DirectoryBrowser | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText) | Extensions/MediaPlayer |
| MediaPlayer | MediaPlayer | PositionGauge (ServicePositionGauge), ScreenPath (StaticText), Title (StaticText), album (Label), albumtext (Label), artist (Label), artisttext (Label), coverArt (MediaPixmap), currenttext (Label), genre (Label), genretext (Label), hds_ajutor (StaticText), hds_lista_titlu (Label), hds_tasta_galbena (StaticText), hds_tasta_verde (StaticText), key_help (StaticText), repeat (MultiPixmap), title (Label), titletext (Label), year (Label), yeartext (Label) | Extensions/MediaPlayer |
| MediaPlayerLCDScreen | MediaPlayerLCDScreen | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), text1 (Label), text3 (Label), text4 (Label) | Extensions/MediaPlayer |
| MediaPlayerSettings | MediaPlayerSettings, Setup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) | Extensions/MediaPlayer |
| Pic_Exif | Pic_Exif | ScreenPath (StaticText), Title (StaticText), key_help (StaticText), key_red (StaticText), menu (List) | Extensions/PicturePlayer |
| Pic_Full_View | Pic_Full_View | ScreenPath (StaticText), Title (StaticText), file (StaticText), key_help (StaticText), pic (Pixmap), play_icon (Pixmap), point (Pixmap) | Extensions/PicturePlayer |
| Pic_Setup | PicturePlayerSetup, Setup, Pic_Setup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) | Extensions/PicturePlayer |
| Pic_Thumb | Pic_Thumb | ScreenPath (StaticText), Title (StaticText), frame (MovingPixmap), hds_ajutor (StaticText), hds_pozitie (StaticText), key_help (StaticText) | Extensions/PicturePlayer |
| picshow | picshow | ScreenPath (StaticText), Title (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), label (StaticText), thn (Pixmap) | Extensions/PicturePlayer |
| DiseqcTester | DiseqcTester | CmdText (StaticText), ScreenPath (StaticText), Title (StaticText), failed_counter (StaticText), key_help (StaticText), overall_progress (Progress), progress_list (List), sub_progress (Progress), succeeded_counter (StaticText), untestable_counter (StaticText), witherrors_counter (StaticText) | SystemPlugins/DiseqcTester |
| DiseqcTesterNimSelection | DiseqcTesterNimSelection | ScreenPath (StaticText), Title (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), nimlist (List) | SystemPlugins/DiseqcTester |
| DiseqcTesterTestTypeSelection | DiseqcTesterTestTypeSelection, Setup | ScreenPath (StaticText), Title (StaticText), config (ConfigList), key_green (StaticText), key_help (StaticText), key_red (StaticText) | SystemPlugins/DiseqcTester |
| Satfinder | Satfinder | Frontend (FrontendStatus), ScreenPath (StaticText), Title (StaticText), config (ConfigList), introduction (Label), key_green (StaticText), key_help (StaticText), key_red (StaticText) | SystemPlugins/Satfinder |
| ActiuneTema | ActiuneTema | ScreenPath (StaticText), Title (StaticText), butoane (MenuList), etichete (Label), icoana (Pixmap), jurnal (MenuList), key_help (StaticText), nota (Label), pista (Label), semn (Label), stare (Label), subtitlu (Label), titlu (Label), valori (Label) | SystemPlugins/SkinSelector |
| SkinSelector | SkinSelector | Preview (Pixmap), PreviewMeniu (Pixmap), PreviewOsd (Pixmap), ScreenPath (StaticText), SkinList (MenuList), Title (StaticText), description (StaticText), introduction (StaticText), key_blue (StaticText), key_green (StaticText), key_help (StaticText), key_red (StaticText), key_yellow (StaticText), preview (Pixmap), skins (List) | SystemPlugins/SkinSelector |
