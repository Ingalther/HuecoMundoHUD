// Hueco Mundo HUD - made by Ingalther. Licence: CC BY-NC-SA 4.0 (credit required, no selling).
"Resource/UI/ObjectiveStatusEscort.res"
{
	"ObjectiveStatusEscort"
	{
		"ControlName"		"EditablePanel"
		"fieldName"		"ObjectiveStatusEscort"
		"xpos"		"c-200"
		"ypos"		"r150"
		"zpos"		"1"
		"wide"		"430"
		"tall"		"150"
		"visible"		"1"
		"enabled"		"1"
		"progress_xpos"		"79"
		"progress_wide"		"270"
		"if_multiple_trains"
		{
			"ypos"		"r200"
			"tall"		"200"
		}
	}
	"LevelBar"
	{
		"ControlName"		"ImagePanel"
		"fieldName"		"LevelBar"
		"xpos"		"73"
		"ypos"		"123"
		"zpos"		"0"
		"wide"		"254"
		"tall"		"4"
		"visible"		"1"
		"enabled"		"1"
		"labelText"		""
		"image"		"../hud/cart_track"
		"scaleImage"		"1"
		"if_multiple_trains"
		{
			"ypos"		"126"
			"zpos"		"3"
			"tall"		"12"
			"image"		"../hud/cart_track_neutral_opaque"
		}
		"if_single_with_hills"
		{
			"ypos"		"116"
			"tall"		"18"
			"image"		"../hud/cart_track_neutral_opaque"
		}
	}
	"ProgressBar"
	{
		"ControlName"		"CTFHudEscortProgressBar"
		"fieldName"		"ProgressBar"
		"xpos"		"73"
		"ypos"		"123"
		"zpos"		"4"
		"wide"		"254"
		"tall"		"4"
		"visible"		"0"
		"enabled"		"1"
		"scaleImage"		"1"
		"if_multiple_trains"
		{
			"ypos"		"126"
			"zpos"		"6"
			"tall"		"12"
			"visible"		"1"
		}
	}
	"HomeCPIcon"
	{
		"ControlName"		"ImagePanel"
		"fieldName"		"HomeCPIcon"
		"xpos"		"59"
		"ypos"		"111"
		"zpos"		"1"
		"wide"		"28"
		"tall"		"28"
		"autoResize"		"0"
		"pinCorner"		"0"
		"visible"		"1"
		"enabled"		"1"
		"tabPosition"		"0"
		"labelText"		""
		"image"		"../hud/cart_home_blue"
		"scaleImage"		"1"
		"if_team_red"
		{
			"image"		"../hud/cart_home_red"
		}
		"if_single_with_hills_blue"
		{
			"image"		"../hud/cart_home_blue_opaque"
		}
		"if_single_with_hills_red"
		{
			"image"		"../hud/cart_home_red_opaque"
		}
		"if_multiple_trains"
		{
			"xpos"		"59"
			"zpos"		"5"
			"wide"		"14"
			"tall"		"14"
			"image"		"../hud/cart_track_neutral_opaque"
		}
		"if_multiple_trains_top"
		{
			"ypos"		"125"
		}
		"if_multiple_trains_bottom"
		{
			"ypos"		"125"
		}
		"if_multiple_trains_red"
		{
			"image"		"../hud/cart_home_red_square"
		}
		"if_multiple_trains_blue"
		{
			"image"		"../hud/cart_home_blue_square"
		}
	}
	"SimpleControlPointTemplate"
	{
		"ControlName"		"ImagePanel"
		"fieldName"		"SimpleControlPointTemplate"
		"xpos"		"60"
		"ypos"		"111"
		"zpos"		"1"
		"wide"		"28"
		"tall"		"28"
		"autoResize"		"0"
		"pinCorner"		"0"
		"visible"		"0"
		"enabled"		"1"
		"tabPosition"		"0"
		"labelText"		""
		"image"		"../hud/cart_point_neutral"
		"scaleImage"		"1"
		"if_multiple_trains"
		{
			"xpos"		"61"
			"ypos"		"126"
			"zpos"		"5"
			"wide"		"12"
			"tall"		"12"
		}
	}
	"EscortItemPanel"
	{
		"ControlName"		"EditablePanel"
		"fieldName"		"EscortItemPanel"
		"xpos"		"0"
		"ypos"		"3"
		"zpos"		"2"
		"wide"		"172"
		"tall"		"115"
		"visible"		"1"
		"enabled"		"1"
		"if_multiple_trains"
		{
			"ypos"		"60"
			"zpos"		"8"
			"wide"		"172"
			"tall"		"170"
		}
		"RecedeTime"
		{
			"ControlName"		"CExLabel"
			"fieldName"		"RecedeTime"
			"font"		"HudFontSmallest"
			"xpos"		"81"
			"ypos"		"82"
			"zpos"		"2"
			"wide"		"10"
			"tall"		"10"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"1"
			"enabled"		"1"
			"labelText"		"%recede%"
			"textAlignment"		"center"
			"dulltext"		"0"
			"brighttext"		"0"
			"if_multiple_trains"
			{
				"font"		"ItemFontAttribSmall"
				"xpos"		"81"
				"wide"		"11"
				"tall"		"10"
			}
			"if_multiple_trains_top"
			{
				"ypos"		"50"
			}
			"if_multiple_trains_bottom"
			{
				"ypos"		"79"
			}
		}
		"EscortItemImage"
		{
			"ControlName"		"ImagePanel"
			"fieldName"		"EscortItemImage"
			"xpos"		"66"
			"ypos"		"77"
			"zpos"		"1"
			"wide"		"40"
			"tall"		"40"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"1"
			"enabled"		"1"
			"tabPosition"		"0"
			"labelText"		""
			"image"		"../hud/cart_neutral"
			"scaleImage"		"1"
			"if_team_blue"
			{
				"image"		"../hud/cart_blue"
			}
			"if_team_red"
			{
				"image"		"../hud/cart_red"
			}
			"if_multiple_trains"
			{
				"xpos"		"74"
				"ypos"		"49"
				"wide"		"24"
				"tall"		"24"
			}
		}
		"EscortItemImageBottom"
		{
			"ControlName"		"ImagePanel"
			"fieldName"		"EscortItemImageBottom"
			"xpos"		"66"
			"ypos"		"117"
			"zpos"		"1"
			"wide"		"40"
			"tall"		"40"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"0"
			"enabled"		"1"
			"tabPosition"		"0"
			"labelText"		""
			"image"		"../hud/cart_neutral_bottom"
			"scaleImage"		"1"
			"if_team_blue"
			{
				"image"		"../hud/cart_blue_bottom"
			}
			"if_team_red"
			{
				"image"		"../hud/cart_red_bottom"
			}
			"if_multiple_trains"
			{
				"xpos"		"74"
				"ypos"		"71"
				"wide"		"24"
				"tall"		"24"
			}
		}
		"EscortItemImageAlert"
		{
			"ControlName"		"ImagePanel"
			"fieldName"		"EscortItemImageAlert"
			"xpos"		"42"
			"ypos"		"38"
			"zpos"		"0"
			"wide"		"60"
			"tall"		"30"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"0"
			"enabled"		"1"
			"tabPosition"		"0"
			"labelText"		""
			"image"		"../hud/cart_alert"
			"scaleImage"		"1"
			"if_multiple_trains"
			{
				"xpos"		"62"
				"ypos"		"45"
				"wide"		"48"
				"tall"		"24"
			}
			"if_multiple_trains_bottom"
			{
				"xpos"		"61"
				"ypos"		"74"
			}
		}
		"Speed_Backwards"
		{
			"ControlName"		"ImagePanel"
			"fieldName"		"Speed_Backwards"
			"xpos"		"81"
			"ypos"		"82"
			"zpos"		"2"
			"wide"		"10"
			"tall"		"10"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"0"
			"enabled"		"1"
			"tabPosition"		"0"
			"labelText"		""
			"image"		"../hud/cart_arrow_left"
			"scaleImage"		"1"
			"if_multiple_trains"
			{
				"xpos"		"83"
				"wide"		"6"
				"tall"		"6"
			}
			"if_multiple_trains_top"
			{
				"ypos"		"51"
			}
			"if_multiple_trains_bottom"
			{
				"ypos"		"81"
			}
		}
		"CapPlayerImage"
		{
			"ControlName"		"ImagePanel"
			"fieldName"		"CapPlayerImage"
			"xpos"		"79"
			"ypos"		"80"
			"zpos"		"3"
			"wide"		"6"
			"tall"		"12"
			"visible"		"0"
			"enabled"		"1"
			"image"		"capture_icon_white"
			"scaleImage"		"1"
			"if_multiple_trains"
			{
				"xpos"		"81"
				"wide"		"4"
				"tall"		"8"
			}
			"if_multiple_trains_top"
			{
				"ypos"		"51"
			}
			"if_multiple_trains_bottom"
			{
				"ypos"		"79"
			}
		}
		"CapNumPlayers"
		{
			"ControlName"		"CExLabel"
			"fieldName"		"CapNumPlayers"
			"font"		"HudFontSmallest"
			"xpos"		"85"
			"ypos"		"82"
			"zpos"		"4"
			"wide"		"30"
			"tall"		"10"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"0"
			"enabled"		"1"
			"labelText"		"#ControlPointIconCappers"
			"textAlignment"		"west"
			"dulltext"		"0"
			"brighttext"		"0"
			"if_multiple_trains"
			{
				"font"		"ItemFontAttribSmall"
				"xpos"		"85"
				"wide"		"30"
				"tall"		"10"
			}
			"if_multiple_trains_top"
			{
				"ypos"		"50"
			}
			"if_multiple_trains_bottom"
			{
				"ypos"		"79"
			}
		}
		"Blocked"
		{
			"ControlName"		"ImagePanel"
			"fieldName"		"Blocked"
			"xpos"		"81"
			"ypos"		"82"
			"zpos"		"2"
			"wide"		"10"
			"tall"		"10"
			"autoResize"		"0"
			"pinCorner"		"0"
			"visible"		"0"
			"enabled"		"1"
			"tabPosition"		"0"
			"labelText"		""
			"image"		"../hud/cart_blocked"
			"scaleImage"		"1"
			"if_multiple_trains"
			{
				"xpos"		"83"
				"wide"		"6"
				"tall"		"6"
			}
			"if_multiple_trains_top"
			{
				"ypos"		"51"
			}
			"if_multiple_trains_bottom"
			{
				"ypos"		"81"
			}
		}
		"EscortTeardrop"
		{
			"ControlName"		"EditablePanel"
			"fieldName"		"EscortTeardrop"
			"xpos"		"104"
			"ypos"		"78"
			"zpos"		"20"
			"wide"		"68"
			"tall"		"30"
			"visible"		"0"
			"enabled"		"1"
			"Teardrop"
			{
				"ControlName"		"CIconPanel"
				"fieldName"		"Teardrop"
				"xpos"		"0"
				"ypos"		"0"
				"zpos"		"0"
				"wide"		"54"
				"tall"		"0"
				"visible"		"0"
				"enabled"		"1"
				"scaleImage"		"1"
				"icon"		"cappoint_progressbar_teardrop"
				"iconColor"		"0 0 0 0"
			}
			"ProgressText"
			{
				"ControlName"		"Label"
				"fieldName"		"ProgressText"
				"font"		"DefaultSmall"
				"xpos"		"1"
				"ypos"		"-2"
				"zpos"		"23"
				"wide"		"66"
				"tall"		"34"
				"autoResize"		"0"
				"pinCorner"		"0"
				"visible"		"0"
				"enabled"		"1"
				"labelText"		"progress"
				"dulltext"		"0"
				"brighttext"		"0"
				"centerwrap"		"1"
				"fgcolor_override"		"HM_Bone"
			}
			"Blocked"
			{
				"ControlName"		"CIconPanel"
				"fieldName"		"Blocked"
				"xpos"		"0"
				"ypos"		"0"
				"zpos"		"1"
				"wide"		"68"
				"tall"		"30"
				"visible"		"1"
				"enabled"		"1"
				"scaleImage"		"1"
				"icon"		""
				"iconColor"		"255 255 255 255"
				"border"		"HM_CpNote"
			}
			"Capping"
			{
				"ControlName"		"ImagePanel"
				"fieldName"		"Capping"
				"xpos"		"1"
				"ypos"		"4"
				"zpos"		"1"
				"wide"		"14"
				"tall"		"14"
				"autoResize"		"0"
				"pinCorner"		"0"
				"visible"		"0"
				"enabled"		"1"
				"tabPosition"		"0"
				"labelText"		""
				"image"		"../hud/cart_arrow_right"
				"scaleImage"		"1"
				"if_multiple_trains"
				{
					"wide"		"0"
					"tall"		"0"
				}
			}
			"if_multiple_trains_top"
			{
				"ypos"		"47"
			}
			"if_multiple_trains_bottom"
			{
				"ypos"		"69"
			}
		}
	}
	"HM_EscortStrip"
	{
		"ControlName"		"ImagePanel"
		"fieldName"		"HM_EscortStrip"
		"xpos"		"50"
		"ypos"		"106"
		"zpos"		"-1"
		"wide"		"300"
		"tall"		"40"
		"visible"		"1"
		"enabled"		"1"
		"scaleImage"		"1"
		"image"		"replay/thumbnails/hm/escort_strip"
		"mouseinputenabled"		"0"
		"if_multiple_trains"
		{
			"visible"		"0"
			"wide"		"0"
		}
		"if_single_with_hills"
		{
			"visible"		"0"
			"wide"		"0"
		}
	}
}
