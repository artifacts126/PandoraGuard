###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 21:07:38 20-Mar-2025   ##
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


class Token(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'Token')
        self.state.decl("balance", uint32)

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Token:
        c = Token(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> Token:
        c = Token(project_dir, AddressValue(user))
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
                    if not (msg.value <= 100000):
                        raise RequireException("require(msg.value <= 100000) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] + uint32(msg.value))
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('buy', actual_params, [], wei_amount=wei_amount)
    buy._can_be_external = True

    def transfer(self, value: int, to: AddressValue):
        with self._function_ctx(name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                if zk__is_ext:
                    to = AddressValue(to)

                actual_params = [value, to]

                ## BEGIN Simulate body
                with self._scope():
                    if not (value <= self.state["balance", msg.sender]):
                        raise RequireException("require(value <= balance[me]) failed")
                    self.state["balance", msg.sender] = uint32(self.state["balance", msg.sender] - value)
                    self.state["balance", to] = uint32(self.state["balance", to] + value)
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

    def initialize(self):
        with self._function_ctx(name='initialize') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    pass
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('initialize', actual_params, [])
    initialize._can_be_external = True


def deploy(*, user: Union[None, bytes, str] = None) -> Token:
    user = me if user is None else user
    return Token.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> Token:
    user = me if user is None else user
    return Token.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], Token, 'Token')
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
