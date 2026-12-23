-- Turkish UI dictionary. Written with real Turkish characters; Locale.lua folds them to
-- ASCII while the engine fonts lack those glyphs.
--
-- exact:  whole string must match (an optional leading colour code such as ^7 is ignored)
-- prefix: only the start of the string is replaced, the remainder (names, numbers) is kept
--
-- Do NOT list game terms here (skills, items, modifiers, stat names): they must stay
-- English because the calculation engine parses that text.
return {
	exact = {
		-- Top bar / generic buttons
		["<< Back"] = "<< Geri",
		["Save"] = "Kaydet",
		["Save As"] = "Farklı Kaydet",
		["Cancel"] = "İptal",
		["Close"] = "Kapat",
		["Done"] = "Tamam",
		["Don't Save"] = "Kaydetme",
		["New Folder..."] = "Yeni Klasör...",

		-- Build screen tabs
		["Import/Export Build"] = "Build İçe/Dışa Aktar",
		["Notes"] = "Notlar",
		["Configuration"] = "Yapılandırma",
		["Compare"] = "Karşılaştır",
		["Calcs"] = "Hesaplar",

		-- Passive tree bottom bar
		["Reset Tree"] = "Ağacı Sıfırla",
		["Compare:"] = "Karşılaştır:",
		["Show Node Power:"] = "Node Gücü:",

		-- Main.lua
		["Dismiss"] = "Kapat",
		["Options"] = "Ayarlar",
		["About"] = "Hakkında",
		["Update Available"] = "Güncelleme Mevcut",
		["Check for Update"] = "Güncellemeyi Denetle",
		["Main Skill:"] = "Ana Skill:",

		-- Options popup: sections and labels
		["Application options"] = "Uygulama ayarları",
		["Build-related options"] = "Build ayarları",
		["Connection Protocol:"] = "Bağlantı protokolü:",
		["Proxy server:"] = "Proxy sunucusu:",
		["UI scaling override:"] = "Arayüz ölçeği:",
		["Build save path:"] = "Build kayıt yolu:",
		["Node Power colours:"] = "Node Gücü renkleri:",
		["Hex colour for positive values:"] = "Pozitif değer rengi (hex):",
		["Hex colour for negative values:"] = "Negatif değer rengi (hex):",
		["Hex colour for highlight nodes:"] = "Vurgulu node rengi (hex):",
		["Opt-in to weekly beta test builds:"] = "Haftalık beta sürümlerine katıl:",
		["Show search circles at viewport edge"] = "Ekran kenarında arama daireleri",
		["Styled Tooltips with Flavour Text:"] = "Flavour Text'li tooltip stili:",
		["Show Animations:"] = "Animasyonları göster:",
		["Show all item affixes sliders:"] = "Tüm affix sliderlarını göster:",
		["Disable control scroll interaction:"] = "Kontrollerde kaydırmayı kapat:",
		["Show thousands separators:"] = "Binlik ayracını göster:",
		["Thousands separator:"] = "Binlik ayracı:",
		["Decimal separator:"] = "Ondalık ayracı:",
		["Show build name in window title:"] = "Build adını başlıkta göster:",
		["Default gem quality:"] = "Varsayılan gem kalitesi:",
		["Default item quality:"] = "Varsayılan item kalitesi:",
		["Default character level:"] = "Varsayılan karakter seviyesi:",
		["Default item affix quality:"] = "Varsayılan affix kalitesi:",
		["Show build warnings:"] = "Build uyarılarını göster:",
		["Show tooltips only for affected slots:"] = "Yalnızca etkilenen slot tooltip'i:",
		["Copy augments onto display item:"] = "Augment'leri item'a kopyala:",
		["Show tooltip for unsupported mods :"] = "Desteklenmeyen mod tooltip'i:",
		["Invert slider scroll direction:"] = "Slider kaydırma yönünü ters çevir:",
		["Disable Dev AutoSave:"] = "Dev otomatik kaydı kapat:",

		-- Options popup: dropdown entries
		["Use system default"] = "Sistem varsayılanı",
		["Red & Blue"] = "Kırmızı & Mavi",
		["Red & Green"] = "Kırmızı & Yeşil",
		["Green & Blue"] = "Yeşil & Mavi",

		-- Options popup: tooltips (translated line by line)
		["Changes which protocol is used when downloading updates and importing builds."] = "Güncelleme indirirken ve build içe aktarırken kullanılacak protokolü değiştirir.",
		["Overrides Windows DPI scaling inside Path of Building."] = "Path of Building içinde Windows DPI ölçeklemesini geçersiz kılar.",
		["Choose a percentage between 100% and 250% or revert to the system default."] = "100% ile 250% arasında bir yüzde seçin veya sistem varsayılanına dönün.",
		["Overrides the default save location for builds."] = "Build'ler için varsayılan kayıt konumunu değiştirir.",
		["Changes the colour scheme used for the node power display on the passive tree."] = "Pasif ağaçtaki node gücü gösteriminde kullanılan renk şemasını değiştirir.",
		["Overrides the default hex colour for positive values in breakdowns."] = "Dökümlerdeki pozitif değerler için varsayılan hex rengini değiştirir.",
		["Overrides the default hex colour for negative values in breakdowns."] = "Dökümlerdeki negatif değerler için varsayılan hex rengini değiştirir.",
		["Overrides the default hex colour for highlighting nodes in passive tree search."] = "Pasif ağaç aramasında vurgulanan node'lar için varsayılan hex rengini değiştirir.",
		["If updating while inside a build, please re-load the build after saving."] = "Bir build içindeyken değiştiriyorsanız, kaydettikten sonra build'i yeniden yükleyin.",
		["Display all item affix slots as a stacked list instead of hiding them in dropdowns."] = "Tüm item affix slotlarını açılır menülerde gizlemek yerine alt alta liste olarak gösterir.",
		["Disable changing the values in controls such as dropdowns or numeric inputs when using the scroll wheel."] = "Fare tekerleği ile açılır menü veya sayısal girişlerdeki değerlerin değişmesini kapatır.",
		["Set the default quality that can be overwritten by build-related quality settings in the skill panel."] = "Skill panelindeki build'e özel kalite ayarlarıyla ezilebilen varsayılan kaliteyi belirler.",
		["Set the default quality that will be applied to newly created or pasted items."] = "Yeni oluşturulan veya yapıştırılan item'lara uygulanacak varsayılan kaliteyi belirler.",
		["Set the default level of your builds. If this is higher than 1, manual level mode will be enabled by default in new builds."] = "Build'lerinizin varsayılan seviyesini belirler. 1'den yüksekse yeni build'lerde manuel seviye modu açık gelir.",
		["Shows comparisons in tooltips only for the slot you are currently placing the item in, instead of all slots."] = "Tooltip karşılaştırmalarını tüm slotlar yerine yalnızca item'ı yerleştirdiğiniz slot için gösterir.",
		["Apply augments and anoints from current gear when comparing new gear, given they are possible to add to the new item."] = "Yeni item karşılaştırılırken, eklenebiliyorsa mevcut ekipmandaki augment ve anoint'leri uygular.",
		["Show ^8(Not supported in PoB yet) ^7next to unsupported mods"] = "Desteklenmeyen mod'ların yanına ^8(PoB'da henüz desteklenmiyor)^7 yazar",
		["Requires PoB to restart for it to take effect"] = "Etkili olması için PoB'un yeniden başlatılması gerekir",
		["Default scroll direction is:"] = "Varsayılan kaydırma yönü:",
		["Scroll Up = Move right"] = "Yukarı kaydır = Sağa git",
		["Scroll Down = Move left"] = "Aşağı kaydır = Sola git",
		["Do not Autosave builds while on Dev branch"] = "Dev branch'indeyken build'leri otomatik kaydetme",
	},
	prefix = {
		["Current build:"] = "Geçerli build:",
		["Version:"] = "Sürüm:",
		["The default location is:"] = "Varsayılan konum:",
		["Expected format is 0x000000. The default value is"] = "Beklenen biçim 0x000000. Varsayılan değer",
	},
}
