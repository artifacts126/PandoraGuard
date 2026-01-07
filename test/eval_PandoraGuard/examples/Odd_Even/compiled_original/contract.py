###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 20:56:39 20-Mar-2025   ##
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


class Odd_Even(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'Odd_Even')
        self.state.decl("admin", AddressValue)
        self.state.decl("sum", uint32)
        self.state.decl("counter", uint256)
        self.state.decl("balance", uint32)
        self.state.decl("players", AddressValue)
        self.state.decl("winner", AddressValue)
        self.state.decl("play_deadline", uint256)
        self.state.decl("_now", uint256)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Odd_Even:
        c = Odd_Even(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Odd_Even:
        c = Odd_Even(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def buy(self, *, wei_amount: int = 0):
        with self._function_ctx(wei_amount=wei_amount, name='buy') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + uint32(msg.value))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('buy', actual_params, [], wei_amount=wei_amount)
    buy._can_be_external = True

    def transfer(self, amount: int, to: AddressValue):
        with self._function_ctx(name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    to = AddressValue(to)

                actual_params = [amount, to]

                ## BEGIN Simulate body
                with self._scope():
                    if not (amount <= self.state["balance", msg.sender]):
                        raise RequireException("require(amount <= balance[me]) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - amount)
                    self.state["balance", to] = uint32(self.state["balance", to] + amount)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('transfer', actual_params, [False, False])
    transfer._can_be_external = True

    def sell(self, amount: int):
        with self._function_ctx(name='sell') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [amount]

                ## BEGIN Simulate body
                with self._scope():
                    if not (amount <= self.state["balance", msg.sender]):
                        raise RequireException("require(amount <= balance[me]) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - amount)
                    msg.sender.transfer(amount)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('sell', actual_params, [False])
    sell._can_be_external = True

    def start(self, number: int):
        with self._function_ctx(name='start') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [number]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    if not (self.state["_now"] > self.state["play_deadline"]):
                        raise RequireException("require(_now > play_deadline) failed")
                    if self.state["counter"] >= 1:
                        with self._scope():
                            self.locals.decl("player1", self.state["players", 0])
                            self.state["balance", self.locals["player1"]] = uint32(self.state["balance", self.locals["player1"]] + 1)
                            if self.state["counter"] == 2:
                                with self._scope():
                                    self.locals.decl("player2", self.state["players", 1])
                                    self.state["balance", self.locals["player2"]] = uint32(self.state["balance", self.locals["player2"]] + 1)
                            self.state["counter"] = 0
                    self.state["sum"] = uint32(self.state["sum"] + number)
                    self.state["play_deadline"] = uint256(self.state["_now"] + 2)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('start', actual_params, [False])
    start._can_be_external = True

    def play(self, number: int):
        with self._function_ctx(name='play') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [number]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["_now"] <= self.state["play_deadline"]):
                        raise RequireException("require(_now <= play_deadline) failed")
                    if not (1 <= self.state["balance", msg.sender]):
                        raise RequireException("require(1 <= balance[me]) failed")
                    if not (self.state["counter"] < 2):
                        raise RequireException("require(counter < 2) failed")
                    if not (msg.sender != self.state["admin"]):
                        raise RequireException("require(me != admin) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - 1)
                    self.state["sum"] = uint32(self.state["sum"] + number)
                    self.state["players", self.state["counter"]] = msg.sender
                    self.state["counter"] = uint256(self.state["counter"] + 1)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('play', actual_params, [False])
    play._can_be_external = True

    def select_winner(self):
        with self._function_ctx(name='select_winner') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    if not (self.state["_now"] > self.state["play_deadline"]):
                        raise RequireException("require(_now > play_deadline) failed")
                    if self.state["counter"] == 1:
                        with self._scope():
                            self.locals.decl("player", self.state["players", 0])
                            self.state["balance", self.locals["player"]] = uint32(self.state["balance", self.locals["player"]] + 1)
                    if self.state["counter"] == 2:
                        with self._scope():
                            self.locals.decl("index", uint32(zk__mod(self.state["sum"], 2)))
                            self.state["winner"] = self.state["players", self.locals["index"]]
                            self.state["balance", self.state["winner"]] = uint32(self.state["balance", self.state["winner"]] + 2)
                    self.state["counter"] = 0
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('select_winner', actual_params, [])
    select_winner._can_be_external = True

    def _test_advance_time(self):
        with self._function_ctx(name='_test_advance_time') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["_now"] = uint256(self.state["_now"] + 3)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('_test_advance_time', actual_params, [])
    _test_advance_time._can_be_external = True

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["admin"] = msg.sender
                    self.state["counter"] = 0
                    self.state["_now"] = block.timestamp
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> Odd_Even:
    user = me if user is None else user
    return Odd_Even.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> Odd_Even:
    user = me if user is None else user
    return Odd_Even.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], Odd_Even, 'Odd_Even')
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
