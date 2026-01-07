###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 20:08:46 14-Oct-2025   ##
###########################################
from __future__ import annotations

import os
from enum import IntEnum
from typing import Dict, List, Tuple, Optional, Union, Any

from zkay import my_logging
from zkay.transaction.types import CipherValue, AddressValue, RandomnessValue, PublicKeyValue
from zkay.transaction.offchain import bn128_scalar_field, ContractSimulator, RequireException
from zkay.transaction.int_casts import *
from zkay.transaction.solidity_math import *
from zkay.utils.timer import time_measure

me = None


class DarkForest(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'DarkForest')
        self.state.decl("admin", AddressValue)
        self.state.decl("planet_owner", AddressValue)
        self.state.decl("planet_location_x", uint32)
        self.state.decl("planet_location_y", uint32)
        self.state.decl("planet_location_z", uint32)
        self.state.decl("planet_epoch_population", uint32)
        self.state.decl("planet_epoch_silver", uint32)
        self.state.decl("player_birth_place", uint32)
        self.state.decl("player_location_x", uint32)
        self.state.decl("player_location_y", uint32)
        self.state.decl("player_location_z", uint32)
        self.state.decl("player_attack_x", uint32)
        self.state.decl("player_attack_y", uint32)
        self.state.decl("player_attack_z", uint32)
        self.state.decl("player_population", uint32)
        self.state.decl("player_silver", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> DarkForest:
        c = DarkForest(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> DarkForest:
        c = DarkForest(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def create_or_update_planet(self, planet_ID: int, x: int, y: int):
        with self._function_ctx(name='create_or_update_planet') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [planet_ID, x, y]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    self.state["planet_owner", planet_ID] = msg.sender
                    self.state["planet_location_x", planet_ID] = x
                    self.state["planet_location_y", planet_ID] = y
                    self.state["planet_location_z", planet_ID] = uint32(x + y)
                    self.state["planet_epoch_population", planet_ID] = x
                    self.state["planet_epoch_silver", planet_ID] = y
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('create_or_update_planet', actual_params, [False, False, False])
    create_or_update_planet._can_be_external = True

    def birth(self, place: int):
        with self._function_ctx(name='birth') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [place]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender != self.state["admin"]):
                        raise RequireException("require(me != admin) failed")
                    self.state["player_birth_place", msg.sender] = place
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('birth', actual_params, [False])
    birth._can_be_external = True

    def move(self, distance_x: int, distance_y: int, distance_z: int):
        with self._function_ctx(name='move') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [distance_x, distance_y, distance_z]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender != self.state["admin"]):
                        raise RequireException("require(me != admin) failed")
                    self.state["player_location_x", msg.sender] = uint32(self.state["player_birth_place", msg.sender] + distance_x)
                    self.state["player_location_y", msg.sender] = uint32(self.state["player_birth_place", msg.sender] + distance_y)
                    self.state["player_location_z", msg.sender] = uint32(self.state["player_birth_place", msg.sender] + distance_z)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('move', actual_params, [False, False, False])
    move._can_be_external = True

    def attack_planet(self, range_x: int, range_y: int, range_z: int):
        with self._function_ctx(name='attack_planet') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [range_x, range_y, range_z]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender != self.state["admin"]):
                        raise RequireException("require(me != admin) failed")
                    self.state["player_attack_x", msg.sender] = uint32(self.state["player_location_x", msg.sender] + range_x)
                    self.state["player_attack_y", msg.sender] = uint32(self.state["player_location_y", msg.sender] + range_y)
                    self.state["player_attack_z", msg.sender] = uint32(self.state["player_location_z", msg.sender] + range_z)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('attack_planet', actual_params, [False, False, False])
    attack_planet._can_be_external = True

    def confirm_attack(self, planet_ID: int, player: AddressValue):
        with self._function_ctx(name='confirm_attack') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    player = AddressValue(player)

                actual_params = [planet_ID, player]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    if not (self.state["player_attack_x", player] == self.state["planet_location_x", planet_ID] and self.state["player_attack_y", player] == self.state["planet_location_y", planet_ID] and self.state["player_attack_z", player] == self.state["planet_location_z", planet_ID]):
                        raise RequireException("require(player_attack_x[player] == planet_location_x[planet_ID] && player_attack_y[player] == planet_location_y[planet_ID] && player_attack_z[player] == planet_location_z[planet_ID]) failed")
                    self.state["planet_owner", planet_ID] = player
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('confirm_attack', actual_params, [False, False])
    confirm_attack._can_be_external = True

    def epoch_add_sources(self, planet_ID: int, player: AddressValue):
        with self._function_ctx(name='epoch_add_sources') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    player = AddressValue(player)

                actual_params = [planet_ID, player]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    self.state["player_population", player] = uint32(self.state["player_population", player] + self.state["planet_epoch_population", planet_ID])
                    self.state["player_silver", player] = uint32(self.state["player_silver", player] + self.state["planet_epoch_silver", planet_ID])
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('epoch_add_sources', actual_params, [False, False])
    epoch_add_sources._can_be_external = True

    def buy_sources(self, population: int, silver: int):
        with self._function_ctx(name='buy_sources') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [population, silver]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender != self.state["admin"]):
                        raise RequireException("require(me != admin) failed")
                    self.state["player_population", msg.sender] = uint32(self.state["player_population", msg.sender] + population)
                    self.state["player_silver", msg.sender] = uint32(self.state["player_silver", msg.sender] + silver)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('buy_sources', actual_params, [False, False])
    buy_sources._can_be_external = True

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["admin"] = msg.sender
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> DarkForest:
    user = me if user is None else user
    return DarkForest.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> DarkForest:
    user = me if user is None else user
    return DarkForest.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], DarkForest, 'DarkForest')
    else:
        import builtins
        builtins.help(val)


if __name__ == '__main__':
    ContractSimulator.use_config_from_manifest(os.path.dirname(os.path.realpath(__file__)))
    me = ContractSimulator.default_address()
    if me is not None:
        me = me.val
    import code
    code.interact(local=globals())
