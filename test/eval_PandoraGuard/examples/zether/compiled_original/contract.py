###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 10:16:26 15-Oct-2025   ##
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


class Zether(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'Zether')
        self.state.decl("EPOCH_SIZE", uint256)
        self.state.decl("lastrollover", uint256)
        self.state.decl("balance", uint32)
        self.state.decl("pending", uint32)
        self.state.decl("vault", uint128)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Zether:
        c = Zether(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Zether:
        c = Zether(project_dir, AddressValue(user))
        ContractSimulator.initialize_keys_for(user)
        c.api.deploy([], [])
        return c

    def fund(self, *, wei_amount: int = 0):
        with self._function_ctx(wei_amount=wei_amount, name='fund') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.rollover(msg.sender)
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + uint32(msg.value))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('fund', actual_params, [], wei_amount=wei_amount)
    fund._can_be_external = True

    def transfer(self, to: AddressValue, val: int):
        with self._function_ctx(name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    to = AddressValue(to)

                actual_params = [to, val]

                ## BEGIN Simulate body
                with self._scope():
                    self.rollover(msg.sender)
                    self.rollover(to)
                    if not (val <= self.state["balance", msg.sender]):
                        raise RequireException("require(val <= balance[me]) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - val)
                    self.state["pending", to] = uint32(self.state["pending", to] + val)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('transfer', actual_params, [False, False])
    transfer._can_be_external = True

    def burn(self, val: int):
        with self._function_ctx(name='burn') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]

                ## BEGIN Simulate body
                with self._scope():
                    self.rollover(msg.sender)
                    if not (val <= self.state["balance", msg.sender]):
                        raise RequireException("require(val <= balance[me]) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - val)
                    msg.sender.transfer(val)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('burn', actual_params, [False])
    burn._can_be_external = True

    def into_vault(self, val: int):
        with self._function_ctx(name='into_vault') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]

                ## BEGIN Simulate body
                with self._scope():
                    self.rollover(msg.sender)
                    if not (val <= self.state["balance", msg.sender]):
                        raise RequireException("require(val <= balance[me]) failed")
                    self.state["vault", msg.sender] = uint128(self.state["vault", msg.sender] + val)
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - val)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('into_vault', actual_params, [False])
    into_vault._can_be_external = True

    def from_vault(self, val: int):
        with self._function_ctx(name='from_vault') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]

                ## BEGIN Simulate body
                with self._scope():
                    if not (val <= self.state["vault", msg.sender]):
                        raise RequireException("require(val <= vault[me]) failed")
                    self.state["vault", msg.sender] = uint128(self.state["vault", msg.sender] - val)
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + val)
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('from_vault', actual_params, [False])
    from_vault._can_be_external = True

    def rollover(self, y: AddressValue):
        with self._function_ctx() as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            ## BEGIN Simulate body
            with self._scope():
                self.locals.decl("e", uint256(zk__div(block.number, self.state["EPOCH_SIZE"])))
                if self.state["lastrollover", y] < self.locals["e"]:
                    with self._scope():
                        self.state["balance", y] = uint32(self.state["balance", y] + self.state["pending", y])
                        self.state["pending", y] = 0
                        self.state["lastrollover", y] = self.locals["e"]
            ## END Simulate body
    rollover._can_be_external = False

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["EPOCH_SIZE"] = 1
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> Zether:
    user = me if user is None else user
    return Zether.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> Zether:
    user = me if user is None else user
    return Zether.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], Zether, 'Zether')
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
