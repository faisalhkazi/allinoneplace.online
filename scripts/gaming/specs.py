# Gaming Utility & Skill Lab: one entry per tool page under /gaming/<slug>/.
# Fragments live in scripts/gaming/<slug>.html (page body, then <!--SCRIPT-->, then the tool logic).
CATS = {
    'aim': 'Aim & settings',
    'test': 'Skill & hardware tests',
    'mobile': 'Mobile gaming',
    'create': 'Names & creative',
}

SPECS = [
    {
        'slug': 'sensitivity-converter',
        'name': 'FPS Sensitivity Converter & eDPI Calculator',
        'title': 'FPS Sensitivity Converter & eDPI Calculator',
        'short': 'Convert mouse sensitivity between Valorant, CS2, Apex, Fortnite, Marvel Rivals and Warzone. See eDPI and cm/360.',
        'desc': 'Free FPS sensitivity converter and eDPI calculator. Convert your mouse sensitivity between Valorant, CS2, Apex Legends, Fortnite, Marvel Rivals and Warzone, with cm/360 and in/360.',
        'cat': 'aim',
        'desktop': True,
        'intro': 'Switching shooters should not mean relearning your aim. Pick the game you play now, the game you are moving to, and enter your sensitivity and mouse DPI. The converter keeps your physical mouse distance for a full 360-degree turn the same, so your muscle memory carries over. It also shows your eDPI, cm/360 and in/360.',
        'how': [
            'Choose the game you play now in <strong>From game</strong> and the new one in <strong>To game</strong>.',
            'Enter your current in-game sensitivity and your mouse DPI (check your mouse software if you are not sure).',
            'Read the converted sensitivity, then type that value into the new game. Use the copy buttons to save the result.',
            'Use the popular conversions to jump to common pairs. The page link updates, so you can bookmark or share your exact setup.',
        ],
        'faq': [
            ['What is eDPI?', 'eDPI means effective dots per inch. It is your mouse DPI multiplied by your in-game sensitivity. It lets players in the same game compare sensitivity on a like-for-like basis, as long as they use the same game.'],
            ['What does cm/360 mean?', 'It is how far you move the mouse, in centimetres, to turn your character a full 360 degrees. It is the fairest way to compare sensitivity between different games, because it does not depend on each game\'s own sensitivity scale.'],
            ['Why does my aim still feel different after converting?', 'The converter matches the 360-degree turn distance. Field of view, scope zoom multipliers, in-game acceleration, raw input settings and aim-down-sights scaling still differ between games, so it can feel slightly different. Test in a practice range and adjust by small steps.'],
            ['Are the game values exact?', 'The yaw values come from community measurements, not from official game documentation. Valorant, CS2, Apex and Warzone are well established. Fortnite and Marvel Rivals are less certain, so the page marks them. If a number feels off, turn a full 360 in the game and measure it with a ruler.'],
            ['Does it work for scoped or ADS sensitivity?', 'It converts the main (hip-fire or general) sensitivity. Scope and aim-down-sights multipliers use each game\'s own rules, so set those inside the game after converting.'],
            ['Is my data sent anywhere?', 'No. Everything runs in your browser. Your last values are remembered on your device only, using local storage.'],
        ],
    },
    {
        'slug': 'crosshair-generator',
        'name': 'Valorant & CS2 Crosshair Generator',
        'title': 'Valorant & CS2 Crosshair Generator with Live Preview',
        'short': 'Design a crosshair with a live preview, then copy the Valorant settings list or the CS2 console commands.',
        'desc': 'Free crosshair generator for Valorant and CS2. Live preview on light, dark and bright backgrounds. Copy your Valorant settings or CS2 console commands in one click.',
        'cat': 'aim',
        'desktop': True,
        'intro': 'Design a crosshair and see it on light, dark and bright backgrounds before you play. Choose Valorant or CS2, adjust the colour, centre dot, lines and outline, then copy the exact settings. For CS2 you get console commands to paste in. For Valorant you get a clear settings list to match in the game\'s crosshair menu.',
        'how': [
            'Pick <strong>Valorant</strong> or <strong>CS2</strong> at the top.',
            'Change the colour, centre dot, line length, thickness, gap and outline. The preview updates as you move each control.',
            'Switch the preview background to check that the crosshair is visible on light, dark and bright maps.',
            'For CS2, copy the console commands and paste them into the in-game console. For Valorant, copy the settings list and enter the values in Settings, then Crosshair.',
        ],
        'faq': [
            ['Why is there no Valorant profile code?', 'Riot has not published the format of its import codes, so a code made from guesswork could fail or change your crosshair in unexpected ways. The settings list uses the same names and ranges as the game menu, so you can enter it by hand in under a minute.'],
            ['How do I use the CS2 commands?', 'Open the developer console in CS2 (you may need to enable it in the game settings), paste the single-line command and press Enter. To keep it, add the commands to your autoexec.cfg file.'],
            ['Is the preview exactly what I will see in game?', 'It is close, but not pixel perfect. The preview is zoomed in so the shapes are easy to see, and each game scales its crosshair with screen resolution. Check the result in a practice range and fine-tune.'],
            ['Which colour is best?', 'Pick a colour that stands out on the maps you play. Bright green, cyan and magenta are popular because they are rare in environments. Use the backgrounds in the preview to test.'],
            ['Is my crosshair saved?', 'Your last design is remembered on this device only, using local storage. Nothing is uploaded.'],
        ],
    },
]
