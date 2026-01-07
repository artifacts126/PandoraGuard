###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:43:01 06-Jan-2026   ##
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
        self.state.decl("balance", uint32, cipher=True, crypto_backend="elgamal")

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
        c.constructor()
        return c

    def constructor(self):
        with self._function_ctx(name='constructor') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    pass
                ## END Simulate body

                if zk__is_ext:
                    # Deploy contract
                    self.api.deploy(actual_params, [])
    constructor._can_be_external = True

    def buy(self, *, wei_amount: int = 0):
        with self._function_ctx(3, wei_amount=wei_amount, name='buy') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []
                zk__out: List[int] = [0 for _ in range(4)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 4):
                        raise RequireException("require(zk__out.length == 4) failed")
                    zk__in: List[int] = [0 for _ in range(7)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__buy, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('buy', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('buy', actual_params, [False, False], wei_amount=wei_amount)
    buy._can_be_external = True

    def _zk__buy(self, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(3) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 4) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 4 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 5) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 5 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_plain': int(),
                }

                if not (msg.value <= 100000):
                    raise RequireException("require(msg.value <= 100000) failed")
                # balance[me] = addhom(unhom(balance[me]) + reveal(uint32(msg.value), me));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain"] = uint32(msg.value)
                zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(zk__priv["secret0_plain"] + zk__data["zk__in1_plain"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain"])
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 4] = self.api.serialize_circuit_outputs(zk__data, [0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 0])
    _zk__buy._can_be_external = False

    def transfer(self, value: int, to: str):
        with self._function_ctx(10, name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'value': int(), 'value_R': RandomnessValue(crypto_backend="elgamal"),
                }

                to = AddressValue(to)

                # Encrypt parameters
                zk__priv["value"] = value
                value, zk__priv["value_R"] = self.api.enc(zk__priv["value"], crypto_backend="elgamal")
                actual_params = [value, to]
                zk__out: List[int] = [0 for _ in range(13)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 13):
                        raise RequireException("require(zk__out.length == 13) failed")
                    zk__in: List[int] = [0 for _ in range(24)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = value[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__transfer, value, to, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('transfer', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('transfer', actual_params, [True, False, False, False])
    transfer._can_be_external = True

    def _zk__transfer(self, value: CipherValue, to: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(8) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_value': int(), 'zk__in0_cipher_value_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_value_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 13) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 13 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_value': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_cipher_value': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_key_to': PublicKeyValue(crypto_backend="elgamal"),
                    'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(value) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_cipher_value"] = value
                zk__priv["secret0_plain_value"], zk__priv["zk__in0_cipher_value_R"] = self.api.dec(zk__data["zk__in0_cipher_value"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain_value"]) <= self.api.range_checked(zk__priv["secret2_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(value <= balance[me], all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - unhom(value));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret0_plain_value"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[to] = balance[to] + reveal(value, to);
                # {
                zk__data["zk__in3_key_to"] = self.api.get_keystore("elgamal").getPk(to)
                zk__data["zk__in4_cipher"] = self.state["balance", to]
                zk__data["zk__out2_cipher_value"], zk__priv["zk__out2_cipher_value_R"] = self.api.enc(zk__priv["secret0_plain_value"], to, crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', to, zk__data["zk__in4_cipher"], zk__data["zk__out2_cipher_value"])

                self.state["balance", to] = zk__data["zk__out3_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_value"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 14] = zk__data["zk__in3_key_to"][0:2]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 18] = zk__data["zk__in4_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 13] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 0, 0])
    _zk__transfer._can_be_external = False

    def sell(self, amount: int):
        with self._function_ctx(9, name='sell') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'amount': int(), 'amount_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["amount"] = amount
                amount, zk__priv["amount_R"] = self.api.enc(zk__priv["amount"], crypto_backend="elgamal")
                actual_params = [amount]
                zk__out: List[int] = [0 for _ in range(6)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 6):
                        raise RequireException("require(zk__out.length == 6) failed")
                    zk__in: List[int] = [0 for _ in range(18)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = amount[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__sell, amount, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('sell', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('sell', actual_params, [True, False, False])
    sell._can_be_external = True

    def _zk__sell(self, amount: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(7) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_amount': int(), 'zk__in0_cipher_amount_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 6) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 6 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 12) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 12 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_plain_amount': int(), 'zk__in0_cipher_amount': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(amount) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_cipher_amount"] = amount
                zk__priv["secret0_plain_amount"], zk__priv["zk__in0_cipher_amount_R"] = self.api.dec(zk__data["zk__in0_cipher_amount"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain_amount"]) <= self.api.range_checked(zk__priv["secret2_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(amount <= balance[me], all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - unhom(amount));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret0_plain_amount"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # msg.sender.transfer(reveal(amount, all));
                # {
                zk__data["zk__out2_plain_amount"] = uint32(zk__priv["secret0_plain_amount"])

                msg.sender.transfer(zk__data["zk__out2_plain_amount"])
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_amount"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 6] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 32])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 0])
    _zk__sell._can_be_external = False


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
