import os
import random

from ..state import load_json, save_json
from .base import NOBODY, ResponderModule, can_manage

BOBZ = 440951009880178688
STATE_FILE = os.path.join("state", "bobz.json")
SPECS = {
    "Death Knight": ("Blood", "Frost", "Unholy"),
    "Demon Hunter": ("Havoc", "Vengeance", "Devourer"),
    "Druid": ("Balance", "Feral", "Guardian", "Restoration"),
    "Evoker": ("Devastation", "Preservation", "Augmentation"),
    "Hunter": ("Beast Mastery", "Marksmanship", "Survival"),
    "Mage": ("Arcane", "Fire", "Frost"),
    "Monk": ("Brewmaster", "Mistweaver", "Windwalker"),
    "Paladin": ("Holy", "Protection", "Retribution"),
    "Priest": ("Discipline", "Holy", "Shadow"),
    "Rogue": ("Assassination", "Outlaw", "Subtlety"),
    "Shaman": ("Elemental", "Enhancement", "Restoration"),
    "Warlock": ("Affliction", "Demonology", "Destruction"),
    "Warrior": ("Arms", "Fury", "Protection"),
}
OPENERS = (
    "After careful consultation with absolutely nobody,",
    "The spreadsheet has been consulted, ignored, and replaced with a dice roll:",
    "In a decision that will definitely stick this time,",
    "Bless him. This patch,",
    "Gather round, everyone, it's that time again:",
    "Sources close to Bobz's alt list confirm",
)
VERDICTS = (
    "I'm sure he'll stick with this one. Truly. Hand on heart.",
    "Officers, don't bother learning his rotation. You'll need to unlearn it by Tuesday.",
    "His previous main has been informed and is taking it well.",
    "Please be patient with him, he's new. Again.",
    "Bold choice. It won't last, but bold.",
    "Somewhere, a Raider.IO score just died of loneliness.",
    "We believe in you, Bobz. That's a lie, but we believe in the dice.",
    "Let's all clap so he feels included.",
    "His bank alt has more commitment than he does.",
    "The guild has pre-ordered his next reroll announcement.",
)
COUNT_LINES = (
    "Confirmed rerolls so far: **{n}**. Commitment issues: also confirmed.",
    "Official reroll count: **{n}**. A guild record nobody asked for.",
    "That makes **{n}** confirmed rerolls. Bless.",
    "Reroll tally: **{n}**. His therapist has been notified.",
)


class BobzModule(ResponderModule):
    name = "Bobz"
    commands = ("bobz",)

    def __init__(self, bot):
        super().__init__(bot)
        state = load_json(STATE_FILE, {})
        self.rerolls = state.get("rerolls", 0) if isinstance(state, dict) else 0

    async def help_text(self):
        p = self.config.prefix
        content = (
            "__Description__: Decides which class Bobz is rerolling to this patch, since he can't.\n"
            f"__Usage__: `{p}bobz`, `{p}bobz count` for his confirmed rerolls\n"
            f"__Officers__: `{p}bobz reroll` when he confirms another one, `{p}bobz undo`, `{p}bobz set 12`"
        )
        return self.name, content

    def count_line(self):
        if not self.rerolls:
            return "Confirmed rerolls so far: **0**. Enjoy it while it lasts."
        return random.choice(COUNT_LINES).format(n=self.rerolls)

    async def respond(self, message, word, args):
        action = args[0].lower() if args else ""
        if not action:
            cls = random.choice(list(SPECS))
            spec = random.choice(SPECS[cls])
            text = (
                f"🎲 {random.choice(OPENERS)} <@{BOBZ}> is rolling **{spec} {cls}**.\n"
                f"{random.choice(VERDICTS)}"
            )
            await message.reply(text, allowed_mentions=NOBODY)
            return
        if action == "count":
            await message.reply(f"<@{BOBZ}>: {self.count_line()}", allowed_mentions=NOBODY)
            return

        if not can_manage(message.author):
            await message.reply("Only officers get to keep score of Bobz's life choices.")
            return
        if action == "reroll":
            self.rerolls += 1
            reply = f"📝 Another one. <@{BOBZ}> has now confirmed **{self.rerolls}** reroll{'s' if self.rerolls != 1 else ''}. Nobody is surprised."
        elif action == "undo":
            self.rerolls = max(0, self.rerolls - 1)
            reply = f"Fine, struck one off. **{self.rerolls}** confirmed rerolls. For now."
        elif action == "set" and len(args) > 1 and args[1].isdigit():
            self.rerolls = int(args[1])
            reply = f"Reroll count set to **{self.rerolls}**. History has been rewritten, much like his character list."
        else:
            p = self.config.prefix
            await message.reply(f"Usage: `{p}bobz`, `{p}bobz count`, or officers: `{p}bobz reroll`, `{p}bobz undo`, `{p}bobz set 12`")
            return
        save_json(STATE_FILE, {"rerolls": self.rerolls})
        await message.reply(reply, allowed_mentions=NOBODY)
