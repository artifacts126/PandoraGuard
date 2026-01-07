###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 23:45:30 04-Jan-2026   ##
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


class SharedProd(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'SharedProd')
        self.state.decl("owner", AddressValue)
        self.state.decl("secret", uint32)
        self.state.decl("secret_result", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> SharedProd:
        c = SharedProd(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> SharedProd:
        c = SharedProd(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def set_secret(self, x: int):
        with self._function_ctx(name='set_secret') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [x]

                ## BEGIN Simulate body
                with self._scope():
                    if not (msg.sender == self.state["owner"]):
                        raise RequireException("require(me == owner) failed")
                    self.state["secret"] = x
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('set_secret', actual_params, [False])
    set_secret._can_be_external = True

    def foo(self, x: int):
        with self._function_ctx(name='foo') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [x]

                ## BEGIN Simulate body
                with self._scope():
                    self.state["secret_result", msg.sender] = uint32(self.state["secret"] * x)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('foo', actual_params, [False])
    foo._can_be_external = True

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["owner"] = msg.sender
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> SharedProd:
    user = me if user is None else user
    return SharedProd.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> SharedProd:
    user = me if user is None else user
    return SharedProd.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], SharedProd, 'SharedProd')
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
