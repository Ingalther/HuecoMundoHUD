// Hueco Mundo HUD - made by Ingalther. Licence: CC BY-NC-SA 4.0 (credit required, no selling).
"Resource/UI/HudRoundCounter.res"
{
	"RoundCounter"
	{
		"fieldName"		"RoundCounter"
		"xpos"		"cs-0.5"
		"ypos"		"0"
		"zpos"		"2"
		"wide"		"300"
		"tall"		"25"
		"visible"		"1"
		"enabled"		"1"
		"proportionaltoparent"		"1"
		"starting_width"		"20"
		"width_per_round"		"24"
		"indicator_start_offset"		"3"
		"indicator_max_wide"		"40"
		"RoundIndicatorPanel_kv"
		{
			"ypos"		"4"
			"wide"		"7"
			"tall"		"5"
			"zpos"		"7"
			"image"		"replay/thumbnails/hm/round_off"
			"scaleImage"		"1"
		}
		"RoundWinPanelRed_kv"
		{
			"ypos"		"4"
			"wide"		"7"
			"tall"		"5"
			"zpos"		"8"
			"image"		"replay/thumbnails/hm/round_red"
			"scaleImage"		"1"
		}
		"RoundWinPanelBlue_kv"
		{
			"ypos"		"4"
			"wide"		"7"
			"tall"		"5"
			"zpos"		"8"
			"image"		"replay/thumbnails/hm/round_blue"
			"scaleImage"		"1"
		}
	}
	"Background"
	{
		"ControlName"		"ImagePanel"
		"fieldName"		"Background"
		"xpos"		"cs-0.5"
		"ypos"		"0"
		"zpos"		"5"
		"wide"		"0"
		"tall"		"0"
		"backgroundtype"		"2"
		"proportionaltoparent"		"1"
		"image"		"replay/thumbnails/hm/blank"
		"scaleimage"		"1"
		"visible"		"0"
	}
}
