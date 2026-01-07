###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 21:39:44 14-Oct-2025   ##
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


class Dao(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'Dao')
        self.state.decl("admin", AddressValue)
        self.state.decl("funds", uint32)
        self.state.decl("mean_target", uint32)
        self.state.decl("min_target", uint32)
        self.state.decl("max_target", uint32)
        self.state.decl("counter", uint256)
        self.state.decl("agree_dao", bool)
        self.state.decl("coins", uint32)
        self.state.decl("votes", uint32)
        self.state.decl("accumulated_votes", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Dao:
        c = Dao(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Dao:
        c = Dao(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def set_target(self, mean: int, min: int, max: int):
        with self._function_ctx(name='set_target') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [mean, min, max]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    self.state["mean_target"] = mean
                    self.state["min_target"] = min
                    self.state["max_target"] = max
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('set_target', actual_params, [False, False, False])
    set_target._can_be_external = True

    def fund(self, *, wei_amount: int = 0):
        with self._function_ctx(wei_amount=wei_amount, name='fund') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["coins", msg.sender] = uint32(self.state["coins", msg.sender] + uint32(msg.value))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('fund', actual_params, [], wei_amount=wei_amount)
    fund._can_be_external = True

    def burn(self, val: int):
        with self._function_ctx(name='burn') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["coins", msg.sender] >= val):
                        raise RequireException("require(coins[me] >= val) failed")
                    self.state["coins", msg.sender] = uint32(self.state["coins", msg.sender] - val)
                    msg.sender.transfer(val)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('burn', actual_params, [False])
    burn._can_be_external = True

    def buy_votes(self, vote: int):
        with self._function_ctx(name='buy_votes') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [vote]

                ## BEGIN Simulate body
                with self._scope():
                    if not (self.state["coins", msg.sender] >= vote):
                        raise RequireException("require(coins[me] >= vote) failed")
                    self.state["coins", msg.sender] = uint32(self.state["coins", msg.sender] - vote)
                    self.state["votes", msg.sender] = uint32(self.state["votes", msg.sender] + vote)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('buy_votes', actual_params, [False])
    buy_votes._can_be_external = True

    def start(self, vote: int):
        with self._function_ctx(name='start') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [vote]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    if not (self.state["votes", msg.sender] >= vote):
                        raise RequireException("require(votes[me] >= vote) failed")
                    self.state["funds"] = vote
                    self.state["votes", msg.sender] = uint32(self.state["votes", msg.sender] - vote)
                    self.state["accumulated_votes", msg.sender] = uint32(self.state["accumulated_votes", msg.sender] + vote)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('start', actual_params, [False])
    start._can_be_external = True

    def dao(self, vote: int):
        with self._function_ctx(name='dao') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [vote]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender != self.state["admin"]):
                        raise RequireException("require(me != admin) failed")
                    if not (self.state["votes", msg.sender] >= vote):
                        raise RequireException("require(votes[me] >= vote) failed")
                    self.state["funds"] = uint32(self.state["funds"] + vote)
                    self.state["votes", msg.sender] = uint32(self.state["votes", msg.sender] - vote)
                    self.state["accumulated_votes", msg.sender] = uint32(self.state["accumulated_votes", msg.sender] + vote)
                    self.state["counter"] = uint256(self.state["counter"] + 1)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('dao', actual_params, [False])
    dao._can_be_external = True

    def decide(self):
        with self._function_ctx(name='decide') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["admin"]):
                        raise RequireException("require(me == admin) failed")
                    if not (self.state["funds"] >= self.state["min_target"] and self.state["funds"] <= self.state["max_target"] and self.state["funds"] >= uint256(self.state["mean_target"] * self.state["counter"])):
                        raise RequireException("require(funds >= min_target && funds <= max_target && funds >= mean_target * counter) failed")
                    self.state["agree_dao"] = True
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('decide', actual_params, [])
    decide._can_be_external = True

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["admin"] = msg.sender
                    self.state["agree_dao"] = False
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> Dao:
    user = me if user is None else user
    return Dao.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> Dao:
    user = me if user is None else user
    return Dao.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], Dao, 'Dao')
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
