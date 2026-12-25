"""Panels the game shows now and then: the round timer's states, the rounds of a match, the stopwatch, the tournament
box, votes, arena, sudden death, Mann vs. Machine, the menu's notifications. Each function gets the panel's parsed .res
(kv) and changes it in place; RES names the file of each (build.build_hud)."""
import re

import kv

T = 'replay/thumbnails/hm/'
BONE, BONE_MID, ASH = 'HM_Bone', 'HM_BoneMid', 'HM_Ash'


def _body(root):
    return next(e[1] for e in root if isinstance(e[1], list))


def _set(body, name, **kw):
    """Sets keys of a panel. One that TF2 dropped is reported by kv (build's warnings) and left alone."""
    kv.setmany(kv.find(body, name), **kw)


def _nine(px=4, src=8):
    """The corners of the 32 px panel pictures (art.scalable_panel) as a 9-slice."""
    return dict(src_corner_width=src, src_corner_height=src, draw_corner_width=px, draw_corner_height=px)


# ------------------------------------------------------------------ the top strip: timer, rounds
BAND = 33                                  # HM_TopBand (hudmatchstatus.res, BGFrame): it starts 5 above the screen
STATE = (98, 24, 13)                       # a state's plate under the time: wide, y, tall
STATE_FOOT = STATE[1] + STATE[2]
TIMER_STATES = ('WaitingForPlayers', 'Overtime', 'SuddenDeath', 'Setup', 'ServerTimeLimit')
DELTA = dict(delta_item_start_y=25, delta_item_end_y=41, delta_item_font='HM_TimeAdd',
             PositiveColor='46 214 140 255', NegativeColor='222 58 72 255')
DELTA_X = 11                               # half of "+0:30" in HM_TimeAdd
TIMER_W = 110                              # the timer's panel (stock's outside a match; 130 in one)
ROUND = (7, 5)                             # a round's mark


def patch_timepanel(root):
    """The round timer's states in a match (waiting for players, setup, overtime, sudden death, the server's time left):
    the game hides their stock plates there, and the words stood straight over the map under the strip. A torn plate of
    ours carries them. The game takes the plate away when a label is wider than it (CheckClockLabelLength): both have
    one width."""
    body = _body(root)
    w, y, h = STATE
    for name in TIMER_STATES:
        # the server's time left can stay on through overtime: behind it
        z = 5 if name == 'ServerTimeLimit' else 7
        label = kv.find(body, name + 'Label')
        plate = kv.find(body, name + ('LabelBG' if name == 'ServerTimeLimit' else 'BG'))
        for blk, extra in ((label, dict(zpos=z + 1)), (plate, dict(zpos=z, proportionaltoparent=1, image=T + 'state_plate',
                                                                   src_corner_width=0, src_corner_height=0,
                                                                   draw_corner_width=0, draw_corner_height=0))):
            match = kv.find(blk, 'if_match') if blk is not None else None
            if match is not None:
                kv.setmany(match, xpos='cs-0.5', ypos=y, wide=w, tall=h, **extra)


def deltas(blk, middle):
    """The time a capture adds ("+3:00") runs under the strip, outlined in the HUD's colours. It is written on the timer
    itself, behind the time: from the stock spot it ran through the digits."""
    match = kv.find(blk, 'if_match')
    if match is not None:
        kv.setmany(match, delta_item_x=middle - DELTA_X, **DELTA)


def patch_koth(root):
    body = _body(root)
    for name, middle in (('BlueTimer', 32), ('RedTimer', 68)):      # under its own time
        deltas(kv.find(body, name), middle)


def patch_roundcounter(root):
    """The rounds of a match. The stock plate behind them (a blue and red trapezoid with a tan rim) lay over the HUD's
    own strip, behind the time: gone. The rounds to win and the wins are slanted marks over the time, BLU's left of the
    middle and RED's right of it, lit in the team's colour once won."""
    body = _body(root)
    _set(body, 'Background', visible=0, wide=0, tall=0, image=T + 'blank')
    marks = kv.find(body, 'RoundCounter')
    if marks is None:
        return
    # up to five a side (the game's limit), 8 apart then
    kv.setmany(marks, ypos=0, indicator_start_offset=3, indicator_max_wide=40)
    for name, image in (('RoundIndicatorPanel_kv', 'round_off'), ('RoundWinPanelRed_kv', 'round_red'),
                        ('RoundWinPanelBlue_kv', 'round_blue')):
        _set(marks, name, ypos=4, wide=ROUND[0], tall=ROUND[1], image=T + image, scaleImage=1)


def match_start(body):
    """The two teams' lists as a match starts. 12 against 12: the stock's rows (26 and a gap of 4) leave room for ten,
    the last two players were cut off."""
    for name in ('BluePlayerList', 'RedPlayerList'):
        blk = next((e[1] for e in kv.walk(body) if e[0] == name and isinstance(e[1], list)), None)
        large = kv.find(blk, 'if_large') if blk is not None else None
        if large is not None:
            kv.setmany(large, linespacing=24, linegap=1)


# ------------------------------------------------------------------ stopwatch, tournament
def patch_stopwatch(root):
    """The stopwatch's line about who has to beat the time had a stock picture and lay half on the box: a plate of its
    own under it."""
    body = _body(root)
    for n in ('HudStopWatchDescriptionBG', 'StopWatchDescriptionLabel'):
        blk = kv.find(body, n)
        if blk is None:
            continue
        kv.setmany(blk, ypos=37, tall=13)
        comp = kv.find(blk, 'if_comp')            # the layout with the match strip: 15 lower
        if comp is not None:
            kv.set(comp, 'ypos', 52)
    _set(body, 'HudStopWatchDescriptionBG', image=T + 'panel', **_nine())


TOURNAMENT_Y = 30        # the box before a tournament match, under the match strip


def tournament_box(body):
    """The box before a tournament match ("Waiting for teams to organize"): the match strip lay over its first two
    lines, and the last line's ground over the line above it."""
    box = kv.find(body, 'HudTournament')
    kv.set(box, 'ypos', TOURNAMENT_Y)
    for n in ('BLUE', 'RED'):
        _set(body, 'HudTournament%sBG' % n, **_nine())
    _set(body, 'HudTournamentBGHelp', ypos=55, tall=15)
    _set(body, 'TournamentInstructionsLabel', ypos=57)
    _set(body, 'TournamentInstructionsLabelShadow', ypos=58)


def tournament_setup(root):
    """The F4 box: "Not Ready" was dark red on black, and the name's field ran on under the words after it."""
    body = _body(root)
    _set(body, 'TournamentNotReadyButton', fgcolor='HM_Crimson')
    _set(body, 'TournamentNameEdit', wide=50)


# ------------------------------------------------------------------ votes, the queue
def vote(root):
    """Votes: the header and "Vote Count:" were a dark grey, the divider ran along the top of the latter, and the option
    you chose was stock's blue grey."""
    for ent in kv.walk(root):
        if not isinstance(ent[1], list):
            continue
        name, blk = ent[0], ent[1]
        if name in ('Header', 'VoteCountLabel'):
            kv.set(blk, 'fgcolor_override', BONE_MID)
        if name == 'VoteCountLabel':
            kv.set(blk, 'ypos', 102)
        elif name.endswith('Background_Selected'):
            kv.setmany(blk, fillcolor='30 112 78 235', xpos=6, wide=138)
        elif name.startswith('Divider'):
            kv.set(blk, 'fillcolor', '46 214 140 130')
        elif name == 'FailedTitle':
            kv.set(blk, 'fgcolor_override', 'HM_Crimson')


def queue_status(root):
    """"Searching for a match" in the corner of a running game: small, faint and straight over the sky. Outlined, at full
    strength."""
    body = _body(root)
    _set(body, 'QueueHUDStatus', alpha=255)
    _set(body, 'QueueText', font='HM_SpecHint', fgcolor_override=BONE)


# ------------------------------------------------------------------ arena, sudden death
def arena_counts(root):
    """Arena's players left, under the timer: their boxes covered its state ("Overtime"). A line lower, with the stock's
    foot (right under them is the boss' health in VS Saxton Hale), each number in the middle of its box."""
    body = _body(root)
    for n in ('blueteam', 'redteam'):
        blk = kv.find(body, n)
        if blk is None:
            continue
        kv.set(blk, 'ypos', STATE_FOOT + 1 - 7)       # 7: where its box starts
        _set(blk, 'background', tall=20, **_nine())
        for part, d in (('count', 0), ('countshadow', 1)):
            _set(blk, part, ypos=7 + d, tall=20, font='HudFontMediumSmallBold')
        _set(blk, 'playerimage', ypos=9, tall=16)


ARENA_PAGE = (26, 76, 402, 142)


def arena_winpanel(root):
    """Arena's end of a round. Only its table had a ground: the title and the reason stood straight over the map, and the
    scores' digits over the edge of the stock's team strips. The round's win page (screens.winpanel) in its size, the
    HUD's team strips behind the scores, the digits inside them."""
    body = _body(root)
    kv.setmany(kv.find(body, 'WinPanelBG'), zpos=-1, wide=0, tall=0)      # (the game sets its picture every round)
    x, y, w, h = ARENA_PAGE
    kv.add_block(body, 'HM_ArenaPage', _image('HM_ArenaPage', x, y, w, h, 'arena_page'))
    scores = kv.find(body, 'ArenaWinPanelScores')
    for n, x in (('Blue', 38), ('Red', 199)):
        _set(scores, n + 'ScoreBG', wide=0, tall=0)
        kv.add_block(scores, 'HM_%sScoreBG' % n, _image('HM_%sScoreBG' % n, x, 2, 143, 48, 'score_' + n.lower()))
        _set(scores, n + 'TeamLabel', ypos=16, zpos=1, tall=24, xpos=52 if n == 'Blue' else 228)    # over our strip
        for part, d in (('TeamScore', 0), ('TeamScoreDropshadow', 1)):
            _set(scores, n + part, ypos=1 + d, tall=50, font='ScoreboardTeamName',
                 xpos=(88 if n == 'Blue' else 212) + d)
    # "Playing to 3 wins in a row" on a plate of its own, between the strips and the page
    kv.setmany(scores, ypos=12, tall=66)
    _set(scores, 'ArenaStreaksBG', xpos=110, ypos=50, wide=160, tall=14, image=T + 'state_plate', **_nine(0, 0))
    _set(scores, 'ArenaStreakLabel', xpos=110, ypos=50, wide=160, tall=14)
    for d, n in enumerate(('WinningTeamLabel', 'WinningTeamLabelDropshadow')):
        _set(body, n, ypos=82 + d)
    for d, n in enumerate(('LosingTeamLabel', 'LosingTeamLabelDropshadow')):
        _set(body, n, ypos=82 + d)
    _set(body, 'WinReasonLabel', ypos=99)
    _set(body, 'DetailsLabel', ypos=109)
    _set(body, 'ShadedBar', visible=0, wide=0, tall=0)
    rule = kv.find(body, 'HorizontalLine')
    if rule is not None:
        kv.remove(rule, 'fillcolor')
        kv.setmany(rule, image=T + 'notice_rule', scaleImage=1, ypos=int(kv.get(rule, 'ypos')) - 2, tall=5)


def _image(name, x, y, w, h, image, z=0):
    return {'ControlName': 'ImagePanel', 'fieldName': name, 'xpos': x, 'ypos': y, 'zpos': z, 'wide': w, 'tall': h,
            'visible': 1, 'enabled': 1, 'scaleImage': 1, 'image': T + image, 'mouseinputenabled': 0}


def arena_notice(root):
    """Arena's notice (teams balanced, sitting out): its card was one stretched picture, 200 tall in a panel of 150, so it
    had no foot and a blurred rim."""
    _set(_body(root), 'HudArenaNotificationBG', tall=112, **_nine())


def sudden_death(root):
    """Sudden death's card: the same, and the title's foot stood in the line below."""
    body = _body(root)
    _set(body, 'HudStalemateBG', tall=76, **_nine())
    _set(body, 'StalemateLabel', ypos=11, tall=24)
    _set(body, 'ReasonLabel', ypos=37, tall=32)


def arena_classes(root):
    """Arena's row of your team's classes before a round: three quarters of the stock's size and a little higher, so up to
    twelve stand over the health and the ammo card and the words to change yours over the cards in the middle (they lay on
    them). The game spreads the pictures and their card; build.patch_hudlayout lifts the row in minmode."""
    body = _body(root)
    for n in ('title', 'titleShadow'):
        _set(body, n, ypos=100 + (n != 'title'))
    _set(body, 'background', ypos=124, tall=75)
    _set(body, 'localPlayerBG', ypos=131, wide=34, tall=60)
    for i in range(12):
        _set(body, 'classImage%d' % i, wide=34, tall=68)
    _set(body, 'classImage0', ypos=120)
    for n in ('changeLabel', 'changeLabelShadow'):
        _set(body, n, ypos=201 + (n != 'changeLabel'))


def arena_over_scene(root):
    """Arena's "VS" between the leaders and the countdown to the point stand straight over the scene: outlined."""
    for n in ('vslabel', 'CapCountdownLabel'):
        for ent in kv.walk(root):
            if ent[0] == n and isinstance(ent[1], list):
                kv.setmany(ent[1], font='HM_DamageBig', fgcolor=BONE)


# ------------------------------------------------------------------ PASS Time, Player Destruction
TRACK_Y = 431            # the middle of the ball's track (stock 416): under the cards in the middle of the screen
BALL, SELF = 28, 20


def passtime(root):
    """PASS Time: the ball on its track, your own portrait and the track's upper edge lay on the cards in the middle of the
    screen (ÜberCharge, stickies, an item's meter), which the stock has at the right. The track runs under them, the ball
    and the portrait are as large as the room there. The events' texts ("BLU STOLE THE BALL") stand straight over the
    scene: outlined, and off the cards (in minmode over the crosshair, its numbers are where the stock has them)."""
    body = _body(root)
    bar = kv.find(body, 'ProgressLevelBar')
    tall = int(kv.get(bar, 'tall'))
    kv.set(bar, 'ypos', TRACK_Y - tall // 2)
    for n in ('BlueProgressEnd', 'RedProgressEnd'):
        _set(body, n, ypos=TRACK_Y)
    _set(body, 'ProgressBallIcon', wide=BALL, tall=BALL)
    _set(body, 'ProgressSelfPlayerIcon', wide=SELF, tall=SELF)
    # the carrier's name hangs on the foot of the bar's picture, whose lower third is empty: right under the ball instead
    _set(body, 'ProgressBallCarrierName', ypos=BALL // 2 - 4 - tall // 2)
    _set(body, 'EventTitleLabel', font='HM_Damage', ypos='c94', ypos_minmode='c-70', fgcolor_override='226 226 220 255')
    for n in ('EventBonusLabel', 'EventDetailLabel'):
        _set(body, n, font='HM_TargetName')


COUNT_CARD = (72, 26)    # Player Destruction's countdown
CARRIED_IN = 40          # how far what each team carries stands in from the score panel's ends


def player_destruction(root):
    """Player Destruction: the countdown (to the next zone, the saucer...) stood right behind the cards in the middle of the
    screen, which covered its number. A card of its own under the round's time now. What you carry lay on a spy's
    disguise card in the corner: it stands in the middle of the score panel, between what the two teams carry. Those two
    come in for it: on a 4:3 screen the kill streak's tag covered BLU's."""
    body = _body(root)
    w, h = COUNT_CARD
    box = kv.find(body, 'CountdownContainer')
    kv.setmany(box, xpos='cs-0.5', ypos=STATE_FOOT + 2, wide=w, tall=h)
    _set(box, 'Background', xpos=0, ypos=0, wide=w, tall=h, image=T + 'meter_bg', teambg_2=T + 'meter_bg',
         teambg_3=T + 'meter_bg')
    _set(box, 'CountdownImage', xpos=5, ypos=4, wide=18, tall=18)
    for n, d in (('CountdownLabelTime', 0), ('CountdownLabelTimeTimeShadow', 1)):
        _set(box, n, xpos=(w - 30) // 2 + d, ypos=3 + d, wide=30, tall=20, font='HM_Sticky')
    own = kv.find(body, 'CarriedContainer')
    back = kv.find(own, 'WhiteBG')
    x, y, wide = (int(kv.get(back, k)) for k in ('xpos', 'ypos', 'wide'))
    kv.setmany(own, xpos='c-%d' % (x + wide // 2), ypos=415 - y)
    bars = kv.find(kv.find(body, 'ScoreContainer'), 'ProgressBarContainer')
    for n in ('FlagImage%s', 'Escrow%s', 'Escrow%sShadow'):
        for team, d in (('Blue', CARRIED_IN), ('Red', -CARRIED_IN)):
            blk = kv.find(bars, n % team)
            kv.set(blk, 'xpos', int(kv.get(blk, 'xpos')) + d)


TRAINING_Y = 42          # the tutorial's box: under the match strip and its state plate


def training(root):
    """The tutorial's box with what to do stood at the foot of the screen, on this HUD's cards in the middle (stickies,
    metal): it stands under the timer now (build.ANIMS_MENU drops it in there with each new text). Its card was one
    stretched picture, larger than the box: only a blurred rim of it was seen at the sides."""
    body = _body(root)
    _set(body, 'ObjectiveStatusTraining', xpos='c-150', ypos=TRAINING_Y, wide=300)   # on 4:3 clear of the Engineer's cards
    _set(body, 'HudTrainingMsgBG', xpos=0, ypos=0, wide=300, tall=90, **_nine())
    for n, d in (('GoalLabel', 0), ('GoalLabelShadow', 1)):
        _set(body, n, xpos=d)
    _set(body, 'MsgLabel', xpos=10, font='HM_NoticeBody')
    _set(body, 'PressSpacebarToContinue', xpos=10)


def achievement_row(root):
    """A tracked achievement's progress over the scene: the bar's ground was a faint light one, lost on a bright map
    together with the light bar on it."""
    _set(_body(root), 'ProgressBarBG', fillcolor='30 31 32 220')


# ------------------------------------------------------------------ Mann vs. Machine
MONEY = '132 204 96 255'    # the stock's CreditsGreen is made for tan pages: too dark on ink
MVM_TEXT = {'black': BONE, 'tandarker': BONE_MID}      # the pages' dark texts
MVM_BARS = {'../hud/tournament_panel_blu': 'wave_fill', T + 'panel_blue': 'wave_fill',
            '../hud/tournament_panel_tan': 'wave_track'}


def mvm(root):
    for ent in kv.walk(root):
        if not isinstance(ent[1], list):
            if ent[0].lower() == 'fgcolor' and ent[1].lower() == 'creditsgreen':
                ent[1] = MONEY
            continue
        if ent[0] in ('ProgressBar', 'ProgressBarBG'):      # the wave's and the tank's progress
            image = MVM_BARS.get((kv.get(ent[1], 'image') or '').lower())
            if image:
                kv.setmany(ent[1], image=T + image, **_nine(2))


def mvm_loss(root):
    """Wave lost: the stock's page is light tan with dark texts, ours is ink. The column heads were 6 units tall."""
    mvm(root)
    body = _body(root)
    _set(body, 'HeaderDivider', bgcolor_override='46 214 140 130')
    for ent in kv.walk(body):
        if not isinstance(ent[1], list):
            continue
        text = MVM_TEXT.get((kv.get(ent[1], 'fgcolor') or '').lower())
        if text and not ent[0].lower().endswith('shadow'):
            kv.set(ent[1], 'fgcolor', text)
        if (kv.get(ent[1], 'font') or '').lower() == 'fontstorepricesmall':
            kv.set(ent[1], 'font', 'HudFontSmallest')


def mvm_world_currency(root):
    """Money still on the ground: green on the HUD's emerald, or near black on it. Ink, with a rim."""
    mvm(root)
    body = _body(root)
    _set(body, 'BorderBG', bgcolor_override='46 214 140 255')
    _set(body, 'BackgroundGood', bgcolor_override='9 9 11 245')
    _set(body, 'CurrencyBad', fgcolor=ASH)


def mvm_mannup_entry(root):
    """The tour's progress: the bone text stood on the bright emerald of the bar."""
    mvm(root)
    for ent in kv.walk(root):
        if ent[0] == 'LevelProgressBarFGAnim' and isinstance(ent[1], list):
            kv.set(ent[1], 'bgcolor_override', '24 104 72 255')


def mvm_scoreboard(root):
    """The mission's name, level with the local player's on the scoreboard (screens.scoreboard moves that up)."""
    from screens import MVM_NAME_Y
    mvm(root)
    _set(_body(root), 'PopFileLabel', ypos=MVM_NAME_Y)


def mvm_victory_splash(root):
    """"Victory!" stood straight over the scene: a torn card under it."""
    for ent in kv.walk(root):
        if ent[0] == 'SplashBackground' and isinstance(ent[1], list):
            kv.setmany(ent[1], xpos=15, ypos=4, wide=270, tall=66, image=T + 'countdown_card', src_corner_width=60,
                       src_corner_height=60, draw_corner_width=9, draw_corner_height=9)


def mvm_titles(root):
    """The end of a wave and the robots' victory: the band behind the title (its shadow label's ground) in deep colours
    of the HUD: the stock's grey blue and brick red are lighter than the card."""
    mvm(root)
    for ent in kv.walk(root):
        if isinstance(ent[1], list) and ent[0] in ('WinningTeamLabelDropshadow', 'WaveCompleteLabelShadow'):
            kv.set(ent[1], 'bgcolor_override', '24 40 74 235' if ent[0][:3] == 'Win' else '18 60 44 235')


# ------------------------------------------------------------------ main menu
def menu_toast(root):
    """The notifications at the main menu's edge: near black text (made for the stock's tan card) on ink."""
    for ent in kv.walk(root):
        if isinstance(ent[1], list) and ent[0] in ('TextLabel', 'AvatarTextLabel', 'GenericNotificationToast'):
            for key in ('fgcolor', 'fgcolor_override'):
                if _dark(kv.get(ent[1], key)):
                    kv.set(ent[1], key, BONE)


def _dark(val):
    m = re.fullmatch(r'\s*(\d+)\s+(\d+)\s+(\d+).*', val or '')
    return bool(m) and max(int(x) for x in m.groups()) < 90


def trading(root):
    """The moving dots while the other side has to confirm a trade: near black on ink."""
    for ent in kv.walk(root):
        if ent[0] == 'ConfirmEllipsis' and isinstance(ent[1], list):
            for key in ('fgcolor', 'fgcolor_override'):
                if _dark(kv.get(ent[1], key)):
                    kv.set(ent[1], key, BONE)


RES = {
    'resource/ui/hudobjectivetimepanel.res': patch_timepanel,
    'resource/ui/hudobjectivekothtimepanel.res': patch_koth,
    'resource/ui/hudroundcounter.res': patch_roundcounter,
    'resource/ui/hudstopwatch.res': patch_stopwatch,
    'resource/ui/hudtournamentsetup.res': tournament_setup,
    'resource/ui/votehud.res': vote,
    'resource/ui/ingamequeuestatus.res': queue_status,
    'resource/ui/hudarenaplayercount.res': arena_counts,
    'resource/ui/hudarenaclasslayout.res': arena_classes,
    'resource/ui/hudarenawinpanel.res': arena_winpanel,
    'resource/ui/hudarenanotification.res': arena_notice,
    'resource/ui/hudarenavspanel.res': arena_over_scene,
    'resource/ui/hudarenacappointcountdown.res': arena_over_scene,
    'resource/ui/hudstalemate.res': sudden_death,
    'resource/ui/hudpasstimeballstatus.res': passtime,
    'resource/ui/hudobjectiveplayerdestruction.res': player_destruction,
    'resource/ui/hudachievementtrackeritem.res': achievement_row,
    'resource/ui/hudtraining.res': training,
    'resource/ui/econ/genericnotificationtoastmainmenu.res': menu_toast,
    'resource/ui/econ/tradingpanel.res': trading,
    'resource/ui/wavestatuspanel.res': mvm,
    'resource/ui/tankprogressbar.res': mvm,
    'resource/ui/wavecompletesummarypanel.res': mvm_titles,
    'resource/ui/hudpvewinpanel.res': mvm_titles,
    'resource/ui/mvminworldcurrency.res': mvm_world_currency,
    'resource/ui/mvmwavelosspanel.res': mvm_loss,
    'resource/ui/mvmvictorypanel.res': mvm,
    'resource/ui/mvmvictorymannupentry.res': mvm_mannup_entry,
    'resource/ui/mvmvictorysplash.res': mvm_victory_splash,
    'resource/ui/mvmscoreboard.res': mvm_scoreboard,
    'resource/ui/mvmcreditsubpanel.res': mvm,
}
