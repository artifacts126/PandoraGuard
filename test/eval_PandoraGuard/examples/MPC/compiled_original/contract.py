###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 20:29:59 04-Jan-2026   ##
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


class MPC(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'MPC')
        self.state.decl("receiver", AddressValue)
        self.state.decl("vec", uint32)
        self.state.decl("offset", uint32)
        self.state.decl("result", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> MPC:
        c = MPC(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> MPC:
        c = MPC(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def set_entry(self, val: int, os_zalt: int):
        with self._function_ctx(name='set_entry') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val, os_zalt]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["receiver"]):
                        raise RequireException("require(me == receiver) failed")
                    self.state["vec"] = val
                    self.state["offset"] = os_zalt
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('set_entry', actual_params, [False, False])
    set_entry._can_be_external = True

    def compute(self, index: int, x: int):
        with self._function_ctx(name='compute') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [index, x]

                ## BEGIN Simulate body
                with self._scope():
                    if not (index >= 0 and index <= 9):
                        raise RequireException("require(index >= 0 && index <= 9) failed")
                    self.state["result", index] = uint32((uint32(self.state["vec"] + uint32(self.state["offset"] * index))) * x)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('compute', actual_params, [False, False])
    compute._can_be_external = True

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


def deploy(*, user: Union[None, bytes, str] = None) -> MPC:
    user = me if user is None else user
    return MPC.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> MPC:
    user = me if user is None else user
    return MPC.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], MPC, 'MPC')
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
