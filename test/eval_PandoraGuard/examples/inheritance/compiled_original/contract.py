###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:34:34 06-Jan-2026   ##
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


class Inheritance(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'Inheritance')
        self.state.decl("DAY", uint256)
        self.state.decl("timeUntilAssumedDead", uint256)
        self.state.decl("balance", uint32)
        self.state.decl("total_inheritance_pledged", uint32)
        self.state.decl("inheritance_pledged_recv", uint32)
        self.state.decl("inheritance_pledged_send", uint32)
        self.state.decl("last_seen", uint256)
        self.state.decl("_now", uint256)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Inheritance:
        c = Inheritance(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Inheritance:
        c = Inheritance(project_dir, AddressValue(user))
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
                    self.keep_alive()
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('buy', actual_params, [], wei_amount=wei_amount)
    buy._can_be_external = True

    def sell(self, v: int):
        with self._function_ctx(name='sell') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [v]

                ## BEGIN Simulate body
                with self._scope():
                    if not (uint32(self.state["balance", msg.sender] - self.state["total_inheritance_pledged", msg.sender]) >= v):
                        raise RequireException("require(balance[me] - total_inheritance_pledged[me] >= v) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - v)
                    msg.sender.transfer(v)
                    self.keep_alive()
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('sell', actual_params, [False])
    sell._can_be_external = True

    def transfer(self, v: int, receiver: AddressValue):
        with self._function_ctx(name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    receiver = AddressValue(receiver)

                actual_params = [v, receiver]

                ## BEGIN Simulate body
                with self._scope():
                    if not (uint32(self.state["balance", msg.sender] - self.state["total_inheritance_pledged", msg.sender]) >= v):
                        raise RequireException("require(balance[me] - total_inheritance_pledged[me] >= v) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - v)
                    self.state["balance", receiver] = uint32(self.state["balance", receiver] + v)
                    self.keep_alive()
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('transfer', actual_params, [False, False])
    transfer._can_be_external = True

    def pledge_inheritance(self, recipient: AddressValue, amount: int):
        with self._function_ctx(name='pledge_inheritance') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    recipient = AddressValue(recipient)

                actual_params = [recipient, amount]

                ## BEGIN Simulate body
                with self._scope():
                    self.locals.decl("old_amount", self.state["inheritance_pledged_send", msg.sender, recipient])
                    if not (uint32(uint32(self.state["balance", msg.sender] - self.state["total_inheritance_pledged", msg.sender]) + self.locals["old_amount"]) >= amount):
                        raise RequireException("require(balance[me] - total_inheritance_pledged[me] + old_amount >= amount) failed")
                    self.state["inheritance_pledged_send", msg.sender, recipient] = amount
                    self.state["inheritance_pledged_recv", msg.sender, recipient] = amount
                    self.state["total_inheritance_pledged", msg.sender] = uint32(uint32(self.state["total_inheritance_pledged", msg.sender] + amount) - self.locals["old_amount"])
                    self.keep_alive()
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('pledge_inheritance', actual_params, [False, False])
    pledge_inheritance._can_be_external = True

    def claim_inheritance(self, sender: AddressValue):
        with self._function_ctx(name='claim_inheritance') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    sender = AddressValue(sender)

                actual_params = [sender]

                ## BEGIN Simulate body
                with self._scope():
                    if not (uint256(self.state["_now"] - self.state["last_seen", sender]) >= self.state["timeUntilAssumedDead"]):
                        raise RequireException("require(_now - last_seen[sender] >= timeUntilAssumedDead) failed")
                    self.locals.decl("amount", self.state["inheritance_pledged_recv", sender, msg.sender])
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + self.locals["amount"])
                    self.state["balance", sender] = uint32(self.state["balance", sender] - self.locals["amount"])
                    self.state["total_inheritance_pledged", sender] = uint32(self.state["total_inheritance_pledged", sender] - self.locals["amount"])
                    self.state["inheritance_pledged_recv", sender, msg.sender] = 0
                    self.state["inheritance_pledged_send", sender, msg.sender] = 0
                    self.keep_alive()
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('claim_inheritance', actual_params, [False])
    claim_inheritance._can_be_external = True

    def keep_alive(self):
        with self._function_ctx(name='keep_alive') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["last_seen", msg.sender] = self.state["_now"]
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('keep_alive', actual_params, [])
    keep_alive._can_be_external = True

    def _test_advance_time(self):
        with self._function_ctx(name='_test_advance_time') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["_now"] = uint256(self.state["_now"] + self.state["timeUntilAssumedDead"])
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
                    self.state["DAY"] = 24 * 60 * 60
                    self.state["timeUntilAssumedDead"] = uint256(120 * self.state["DAY"])
                    self.state["_now"] = block.timestamp
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> Inheritance:
    user = me if user is None else user
    return Inheritance.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> Inheritance:
    user = me if user is None else user
    return Inheritance.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], Inheritance, 'Inheritance')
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
