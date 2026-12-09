from BaseClasses import CollectionState

from .bases import PokemonCrystalTestBase

EXPN = "Lavender Radio Tower - EXPN Card"


class ExpnCardRemoteItemsTest(PokemonCrystalTestBase):
    """remote_items creates the Pokegear locations even with randomize_pokegear off."""
    options = {
        "johto_only": "off",
        "remote_items": "true",
        "randomize_pokegear": "false",
    }

    def test_expn_card_requires_power(self):
        loc = self.multiworld.get_location(EXPN, self.player)
        self.assertIsNotNone(loc.address)
        state = CollectionState(self.multiworld)
        self.assertFalse(loc.access_rule(state))
        state.collect(self.world.create_event("EVENT_RESTORED_POWER_TO_KANTO"), prevent_sweep=True)
        self.assertTrue(loc.access_rule(state))


class ExpnCardVanillaPokegearTest(PokemonCrystalTestBase):
    options = {
        "johto_only": "off",
        "remote_items": "false",
        "randomize_pokegear": "false",
    }

    def test_expn_card_is_event_requiring_power(self):
        loc = self.multiworld.get_location(EXPN, self.player)
        self.assertIsNone(loc.address)
        self.assertEqual(loc.item.name, "EXPN Card")
        self.assertFalse(loc.access_rule(CollectionState(self.multiworld)))


class ExpnCardRandomizedPokegearTest(PokemonCrystalTestBase):
    options = {
        "johto_only": "off",
        "randomize_pokegear": "true",
    }

    def test_expn_card_requires_power(self):
        loc = self.multiworld.get_location(EXPN, self.player)
        self.assertFalse(loc.access_rule(CollectionState(self.multiworld)))
