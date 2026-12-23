-- Path of Building (PoE2) - Turkish UI layer (fork)
--
-- Wraps the engine's DrawString/DrawStringWidth and replaces UI text found in the
-- dictionary (src/Locales/tr.lua). Anything not in the dictionary, which includes all
-- game terms, is drawn untouched, so calculations and mod parsing are never affected.
--
-- The SimpleGraphic fonts only contain the 128 ASCII glyphs (extra table entries are
-- ignored by the engine), so Turkish letters cannot be drawn. The dictionary is written
-- with real Turkish characters and ASCII_ONLY folds them (ç->c, ş->s, ı->i ...) when
-- loading. Set it to false if the engine ever gains Unicode glyph support.
local ASCII_ONLY = true

local data = LoadModule("Locales/tr")

-- bulk dictionary for the Configuration tab options; entries in tr.lua take priority
for key, value in pairs(LoadModule("Locales/tr_config")) do
	if data.exact[key] == nil then
		data.exact[key] = value
	end
end

local fold = {
	["ç"] = "c", ["Ç"] = "C", ["ğ"] = "g", ["Ğ"] = "G", ["ı"] = "i", ["İ"] = "I",
	["ö"] = "o", ["Ö"] = "O", ["ş"] = "s", ["Ş"] = "S", ["ü"] = "u", ["Ü"] = "U",
}

local function toAscii(str)
	if not ASCII_ONLY then
		return str
	end
	return (str:gsub("[\194-\244][\128-\191]*", fold))
end

local exact = { }
for key, value in pairs(data.exact) do
	exact[key] = toAscii(value)
end

-- prefix entries translate the start of a string and keep the rest (names, numbers)
local prefixesByByte = { }
for key, value in pairs(data.prefix) do
	local first = key:byte(1)
	prefixesByByte[first] = prefixesByByte[first] or { }
	table.insert(prefixesByByte[first], { key, toAscii(value) })
end

-- sub entries replace a phrase wherever it appears inside a longer, dynamically built string
local subs = { }
for key, value in pairs(data.sub or { }) do
	table.insert(subs, { key, toAscii(value) })
end

local function applySubs(str)
	for _, entry in ipairs(subs) do
		local start, finish = str:find(entry[1], 1, true)
		if start then
			str = str:sub(1, start - 1) .. entry[2] .. str:sub(finish + 1)
		end
	end
	return str
end

local function lookup(str)
	local hit = exact[str]
	if hit then
		return hit
	end
	-- source strings sometimes end in a space (e.g. before a "\n" continuation)
	local trimmed, spaces = str:match("^(.-)(%s+)$")
	if trimmed and trimmed ~= "" then
		hit = exact[trimmed]
		if hit then
			return hit .. spaces
		end
	end
	local list = prefixesByByte[str:byte(1)]
	if list then
		for _, entry in ipairs(list) do
			local key = entry[1]
			if str:sub(1, #key) == key then
				return entry[2] .. str:sub(#key + 1)
			end
		end
	end
end

local cache, cacheSize = { }, 0

local function translate(text)
	if type(text) ~= "string" or text == "" then
		return text
	end
	local cached = cache[text]
	if cached then
		return cached
	end
	local result = lookup(text)
	if not result then
		-- strings may start with a colour code such as ^7 or ^xRRGGBB
		local colour, rest = text:match("^(%^x%x%x%x%x%x%x)(.+)$")
		if not colour then
			colour, rest = text:match("^(%^%d)(.+)$")
		end
		if colour then
			local inner = lookup(rest)
			result = inner and colour .. inner
		end
	end
	result = applySubs(result or text)
	if cacheSize > 4000 then
		-- dynamic strings (numbers, names) would grow the cache forever
		cache, cacheSize = { }, 0
	end
	cache[text] = result
	cacheSize = cacheSize + 1
	return result
end

-- Used where text is split or wrapped before drawing (e.g. Tooltip:AddLine), because the
-- DrawString wrapper below can only match whole strings.
TranslateUI = translate

-- Hover help for the Calcs tab (src/Locales/tr_help.lua). Returns nil when there is no text,
-- so rows without an entry simply show no tooltip. Section titles are looked up with
-- section == nil, rows with the key "<section>|<label>".
local helpData
local function loadHelp()
	helpData = { sections = { }, rows = { } }
	local ok, loaded = pcall(LoadModule, "Locales/tr_help")
	if not ok or type(loaded) ~= "table" then
		return
	end
	for key, value in pairs(loaded.sections or { }) do
		helpData.sections[key] = toAscii(value)
	end
	for key, value in pairs(loaded.rows or { }) do
		helpData.rows[key] = toAscii(value)
	end
end

function TranslateHelp(section, label)
	if not helpData then
		loadHelp()
	end
	label = StripEscapes(label or "")
	if not section then
		return helpData.sections[label]
	end
	return helpData.rows[StripEscapes(section) .. "|" .. label]
end

-- Hover help for the sidebar stats (src/Locales/tr_help_side.lua), keyed by the plain label
-- without colour codes or the trailing colon.
local sideHelp
function TranslateSideHelp(label)
	if not sideHelp then
		sideHelp = { }
		local ok, loaded = pcall(LoadModule, "Locales/tr_help_side")
		if ok and type(loaded) == "table" then
			for key, value in pairs(loaded) do
				sideHelp[key] = toAscii(value)
			end
		end
	end
	label = StripEscapes(label or ""):gsub(":%s*$", "")
	return sideHelp[label]
end

local rawDrawString = DrawString
local rawDrawStringWidth = DrawStringWidth

function DrawString(left, top, align, height, font, text)
	return rawDrawString(left, top, align, height, font, translate(text))
end

function DrawStringWidth(height, font, text)
	return rawDrawStringWidth(height, font, translate(text))
end
