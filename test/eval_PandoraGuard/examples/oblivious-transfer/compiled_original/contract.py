###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 22:16:11 04-Jan-2026   ##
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


class ObliviousTransfer(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'ObliviousTransfer')
        self.state.decl("receiver", AddressValue)
        self.state.decl("b1", uint32)
        self.state.decl("b2", uint32)
        self.state.decl("result", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> ObliviousTransfer:
        c = ObliviousTransfer(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> ObliviousTransfer:
        c = ObliviousTransfer(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def prepare(self, s1: int, s2: int):
        with self._function_ctx(name='prepare') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [s1, s2]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["receiver"]):
                        raise RequireException("require(me == receiver) failed")
                    if not ((s1 == 1 and s2 == 0) or (s1 == 0 and s2 == 1)):
                        raise RequireException("require((s1 == 1 && s2 == 0) || (s1 == 0 && s2 == 1)) failed")
                    self.state["b1"] = s1
                    self.state["b2"] = s2
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('prepare', actual_params, [False, False])
    prepare._can_be_external = True

    def send(self, index: int, x1: int, x2: int):
        with self._function_ctx(name='send') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [index, x1, x2]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender != self.state["receiver"]):
                        raise RequireException("require(me != receiver) failed")
                    if not (index >= 0 and index <= 4):
                        raise RequireException("require(index >= 0 && index <= 4) failed")
                    self.state["result", index] = uint32(uint32(self.state["b1"] * x1) + uint32(self.state["b2"] * x2))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('send', actual_params, [False, False, False])
    send._can_be_external = True

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["receiver"] = msg.sender
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> ObliviousTransfer:
    user = me if user is None else user
    return ObliviousTransfer.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> ObliviousTransfer:
    user = me if user is None else user
    return ObliviousTransfer.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], ObliviousTransfer, 'ObliviousTransfer')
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
