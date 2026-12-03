import random

from .base import NOBODY, ResponderModule

BOBZ = 440951009880178688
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
VERDICTS = (
    "No take-backs.",
    "Start levelling.",
    "The dice have spoken. Your old main is already in the bin.",
    "Enjoy the 3 weeks before you reroll again.",
    "Officers have been notified. Gear is not guaranteed.",
)


class BobzModule(ResponderModule):
    name = "Bobz"
    commands = ("bobz",)

    async def help_text(self):
        return self.name, f"__Description__: Decides which class Bobz is rerolling to this patch.\n__Usage__: `{self.config.prefix}bobz`"

    async def respond(self, message, word, args):
        cls = random.choice(list(SPECS))
        spec = random.choice(SPECS[cls])
        text = f"🎲 <@{BOBZ}> is rolling **{spec} {cls}** this patch. {random.choice(VERDICTS)}"
        await message.reply(text, allowed_mentions=NOBODY)
