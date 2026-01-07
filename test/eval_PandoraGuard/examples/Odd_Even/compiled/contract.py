###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:05 06-Jan-2026   ##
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
        self.state.decl("sum", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("counter", uint256)
        self.state.decl("balance", uint32, cipher=True, crypto_backend="elgamal")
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
                    self.state["admin"] = msg.sender
                ## END Simulate body

                if zk__is_ext:
                    # Deploy contract
                    self.api.deploy(actual_params, [])
    constructor._can_be_external = True

    def _test_advance_time(self):
        with self._function_ctx(name='_test_advance_time') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []

                ## BEGIN Simulate body
                with self._scope():
                    self.state["_now"] += 3
                ## END Simulate body

                if zk__is_ext:
                    # Invoke public transaction
                    return self.api.transact('_test_advance_time', actual_params, [])
    _test_advance_time._can_be_external = True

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

    def transfer(self, amount: int, to: str):
        with self._function_ctx(10, name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'amount': int(), 'amount_R': RandomnessValue(crypto_backend="elgamal"),
                }

                to = AddressValue(to)

                # Encrypt parameters
                zk__priv["amount"] = amount
                amount, zk__priv["amount_R"] = self.api.enc(zk__priv["amount"], crypto_backend="elgamal")
                actual_params = [amount, to]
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
                    zk__in[2:6] = amount[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__transfer, amount, to, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('transfer', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('transfer', actual_params, [True, False, False, False])
    transfer._can_be_external = True

    def _zk__transfer(self, amount: CipherValue, to: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(8) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_amount': int(), 'zk__in0_cipher_amount_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_amount_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 13) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 13 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_amount': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_cipher_amount': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_key_to': PublicKeyValue(crypto_backend="elgamal"),
                    'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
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

                # balance[to] = balance[to] + reveal(amount, to);
                # {
                zk__data["zk__in3_key_to"] = self.api.get_keystore("elgamal").getPk(to)
                zk__data["zk__in4_cipher"] = self.state["balance", to]
                zk__data["zk__out2_cipher_amount"], zk__priv["zk__out2_cipher_amount_R"] = self.api.enc(zk__priv["secret0_plain_amount"], to, crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', to, zk__data["zk__in4_cipher"], zk__data["zk__out2_cipher_amount"])

                self.state["balance", to] = zk__data["zk__out3_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_amount"][0:4]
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
        with self._function_ctx(5, name='sell') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [amount]
                zk__out: List[int] = [0 for _ in range(5)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 5):
                        raise RequireException("require(zk__out.length == 5) failed")
                    zk__in: List[int] = [0 for _ in range(11)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__sell, amount, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('sell', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('sell', actual_params, [False, False, False])
    sell._can_be_external = True

    def _zk__sell(self, amount: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(5) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 5) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 5 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 9) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 9 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_plain_amount': int(), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(reveal(amount, me) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_plain_amount"] = amount
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__data["zk__in0_plain_amount"]) <= self.api.range_checked(zk__priv["secret0_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(amount <= balance[me], all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - reveal(amount, me));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret2_plain"] - zk__data["zk__in0_plain_amount"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                msg.sender.transfer(amount)

                # Serialize input values
                # {
                zk__in[uint256(zk__in_start_idx + 0)] = uint256(zk__data["zk__in0_plain_amount"])
                zk__in[zk__in_start_idx + 1:zk__in_start_idx + 5] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 9] = zk__data["zk__in2_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 5] = self.api.serialize_circuit_outputs(zk__data, [1, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0])
    _zk__sell._can_be_external = False

    def start(self, number: int):
        with self._function_ctx(8, name='start') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'number': int(),
                }

                # Encrypt parameters
                zk__priv["number"] = number
                number = CipherValue(self.api.enc(zk__priv["number"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [number]
                zk__out: List[int] = [0 for _ in range(20)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 20):
                        raise RequireException("require(zk__out.length == 20) failed")
                    zk__in: List[int] = [0 for _ in range(26)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[2:3] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[3:5] = number[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("number", CipherValue([number[0], number[1], zk__in[2]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__start, self.locals["number"], zk__in, 5, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('start', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('start', actual_params, [True, False, False])
    start._can_be_external = True

    def _zk__start(self, number: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_sum': int(), 'zk__in6_cipher_sum_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain_number': int(), 'zk__out4_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 20) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 20 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 21) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 21 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__out4_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_plain': bool(), 'zk__in1_key_player1': PublicKeyValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in3_plain': bool(), 'zk__in4_key_player2': PublicKeyValue(crypto_backend="elgamal"), 'zk__in5_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in6_cipher_sum': CipherValue(crypto_backend="elgamal"),
                    'zk__in7_cipher_number': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in8_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                if not (self.state["_now"] > self.state["play_deadline"]):
                    raise RequireException("require(_now > play_deadline) failed")
                # if (counter >= 1) {
                #     address player1 = players[0];
                #     balance[player1] = balance[player1] + reveal(1, player1);
                #     if (counter == 2) {
                #         address player2 = players[1];
                #         balance[player2] = balance[player2] + reveal(1, player2);
                #     }
                #     counter = 0;
                # }
                # {
                zk__data["zk__in0_plain"] = self.state["counter"] >= 1
                if zk__data["zk__in0_plain"]:
                    with self._scope():
                        self.locals.decl("player1", self.state["players", 0])
                        # balance[player1] = balance[player1] + reveal(1, player1);
                        # {
                        zk__data["zk__in1_key_player1"] = self.api.get_keystore("elgamal").getPk(self.locals["player1"])
                        zk__data["zk__in2_cipher"] = self.state["balance", self.locals["player1"]]
                        zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(1), player1, crypto_backend="elgamal")

                        zk__data["zk__out1_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', player1, zk__data["zk__in2_cipher"], zk__data["zk__out0_cipher"])

                        self.state["balance", self.locals["player1"]] = zk__data["zk__out1_cipher"]
                        # }

                        # if (counter == 2) {
                        #     address player2 = players[1];
                        #     balance[player2] = balance[player2] + reveal(1, player2);
                        # }
                        # {
                        zk__data["zk__in3_plain"] = self.state["counter"] == 2
                        if zk__data["zk__in3_plain"]:
                            with self._scope():
                                self.locals.decl("player2", self.state["players", 1])
                                # balance[player2] = balance[player2] + reveal(1, player2);
                                # {
                                zk__data["zk__in4_key_player2"] = self.api.get_keystore("elgamal").getPk(self.locals["player2"])
                                zk__data["zk__in5_cipher"] = self.state["balance", self.locals["player2"]]
                                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(1), player2, crypto_backend="elgamal")

                                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', player2, zk__data["zk__in5_cipher"], zk__data["zk__out2_cipher"])

                                self.state["balance", self.locals["player2"]] = zk__data["zk__out3_cipher"]
                                # }
                        # }

                        self.state["counter"] = 0
                # }

                # sum = addhom(unhom(sum) + number);
                # {
                zk__data["zk__in6_cipher_sum"] = self.state["sum"]
                zk__priv["secret2_plain_sum"], zk__priv["zk__in6_cipher_sum_R"] = self.api.dec(zk__data["zk__in6_cipher_sum"], uint32, crypto_backend="elgamal")
                zk__data["zk__in7_cipher_number"] = number
                zk__priv["secret4_plain_number"], _ = self.api.dec(zk__data["zk__in7_cipher_number"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in8_key_sender"] = PublicKeyValue([zk__data["zk__in7_cipher_number"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out4_cipher"], zk__priv["zk__out4_cipher_R"] = self.api.enc(uint32(zk__priv["secret2_plain_sum"] + zk__priv["secret4_plain_number"]), msg.sender, crypto_backend="elgamal")

                self.state["sum"] = zk__data["zk__out4_cipher"]
                # }

                self.state["play_deadline"] = uint256(self.state["_now"] + 2)

                # Serialize input values
                # {
                zk__in[uint256(zk__in_start_idx + 0)] = (1 if zk__data["zk__in0_plain"] else 0)
                zk__in[zk__in_start_idx + 1:zk__in_start_idx + 3] = zk__data["zk__in1_key_player1"][0:2]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 7] = zk__data["zk__in2_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 7)] = (1 if zk__data["zk__in3_plain"] else 0)
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 10] = zk__data["zk__in4_key_player2"][0:2]
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 14] = zk__data["zk__in5_cipher"][0:4]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 18] = zk__data["zk__in6_cipher_sum"][0:4]
                zk__in[zk__in_start_idx + 18:zk__in_start_idx + 20] = zk__data["zk__in7_cipher_number"][0:2]
                zk__in[zk__in_start_idx + 20:zk__in_start_idx + 21] = zk__data["zk__in8_key_sender"][0:1]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 20] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [0, 0, 32, 0, 32, 0])
    _zk__start._can_be_external = False

    def play(self, number: int):
        with self._function_ctx(9, name='play') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'number': int(),
                }

                # Encrypt parameters
                zk__priv["number"] = number
                number = CipherValue(self.api.enc(zk__priv["number"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [number]
                zk__out: List[int] = [0 for _ in range(13)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 13):
                        raise RequireException("require(zk__out.length == 13) failed")
                    zk__in: List[int] = [0 for _ in range(22)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(self.state["admin"])
                    zk__in[2:4] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[4:5] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[5:7] = number[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("number", CipherValue([number[0], number[1], zk__in[4]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__play, self.locals["number"], zk__in, 7, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('play', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('play', actual_params, [True, False, False])
    play._can_be_external = True

    def _zk__play(self, number: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(7) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret5_plain_number': int(), 'zk__out2_cipher_number_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 13) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 13 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 15) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 15 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_number': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher_sum': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher_number': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in4_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                if not (self.state["_now"] <= self.state["play_deadline"]):
                    raise RequireException("require(_now <= play_deadline) failed")
                # require(reveal(reveal(1, me) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(uint32(1)) <= self.api.range_checked(zk__priv["secret0_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(1 <= balance[me], all)) failed")
                # }

                if not (self.state["counter"] < 2):
                    raise RequireException("require(counter < 2) failed")
                if not (msg.sender != self.state["admin"]):
                    raise RequireException("require(me != admin) failed")
                # balance[me] = addhom(unhom(balance[me]) - reveal(1, me));
                # {
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret2_plain"] - uint32(1)), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # sum = sum + reveal(number, admin);
                # {
                zk__data["zk__in2_cipher_sum"] = self.state["sum"]
                zk__data["zk__in3_cipher_number"] = number
                zk__priv["secret5_plain_number"], _ = self.api.dec(zk__data["zk__in3_cipher_number"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in4_key_sender"] = PublicKeyValue([zk__data["zk__in3_cipher_number"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out2_cipher_number"], zk__priv["zk__out2_cipher_number_R"] = self.api.enc(zk__priv["secret5_plain_number"], self.state["admin"], crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', self.state["admin"], zk__data["zk__in2_cipher_sum"], zk__data["zk__out2_cipher_number"])

                self.state["sum"] = zk__data["zk__out3_cipher"]
                # }

                self.state["players", self.state["counter"]] = msg.sender
                self.state["counter"] += 1

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher_sum"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 14] = zk__data["zk__in3_cipher_number"][0:2]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 15] = zk__data["zk__in4_key_sender"][0:1]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 13] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0, 32, 0])
    _zk__play._can_be_external = False

    def select_winner(self):
        with self._function_ctx(4, name='select_winner') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []
                zk__out: List[int] = [0 for _ in range(17)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 17):
                        raise RequireException("require(zk__out.length == 17) failed")
                    zk__in: List[int] = [0 for _ in range(20)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__select_winner, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('select_winner', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('select_winner', actual_params, [False, False])
    select_winner._can_be_external = True

    def _zk__select_winner(self, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(4) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret1_plain_sum': int(), 'zk__in4_cipher_sum_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out3_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 17) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 17 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_plain': int(), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__out4_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_plain': bool(), 'zk__in1_key_player': PublicKeyValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in3_plain': bool(), 'zk__in4_cipher_sum': CipherValue(crypto_backend="elgamal"), 'zk__in5_key_winner': PublicKeyValue(crypto_backend="elgamal"), 'zk__in6_cipher': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                if not (self.state["_now"] > self.state["play_deadline"]):
                    raise RequireException("require(_now > play_deadline) failed")
                # if (counter == 1) {
                #     address player = players[0];
                #     balance[player] = balance[player] + reveal(1, player);
                # }
                # {
                zk__data["zk__in0_plain"] = self.state["counter"] == 1
                if zk__data["zk__in0_plain"]:
                    with self._scope():
                        self.locals.decl("player", self.state["players", 0])
                        # balance[player] = balance[player] + reveal(1, player);
                        # {
                        zk__data["zk__in1_key_player"] = self.api.get_keystore("elgamal").getPk(self.locals["player"])
                        zk__data["zk__in2_cipher"] = self.state["balance", self.locals["player"]]
                        zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(1), player, crypto_backend="elgamal")

                        zk__data["zk__out1_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', player, zk__data["zk__in2_cipher"], zk__data["zk__out0_cipher"])

                        self.state["balance", self.locals["player"]] = zk__data["zk__out1_cipher"]
                        # }
                # }

                # if (counter == 2) {
                #     uint index = reveal(unhom(sum) % reveal(2, me), all);
                #     winner = players[index];
                #     balance[winner] = balance[winner] + reveal(2, winner);
                # }
                # {
                zk__data["zk__in3_plain"] = self.state["counter"] == 2
                if zk__data["zk__in3_plain"]:
                    with self._scope():
                        # uint index = reveal(unhom(sum) % reveal(2, me), all);
                        # {
                        zk__data["zk__in4_cipher_sum"] = self.state["sum"]
                        zk__priv["secret1_plain_sum"], zk__priv["zk__in4_cipher_sum_R"] = self.api.dec(zk__data["zk__in4_cipher_sum"], uint32, crypto_backend="elgamal")
                        zk__data["zk__out2_plain"] = uint32(uint32(zk__mod(zk__priv["secret1_plain_sum"], uint32(2))))

                        self.locals.decl("index", zk__data["zk__out2_plain"])
                        # }

                        self.state["winner"] = self.state["players", self.locals["index"]]
                        # balance[winner] = balance[winner] + reveal(2, winner);
                        # {
                        zk__data["zk__in5_key_winner"] = self.api.get_keystore("elgamal").getPk(self.state["winner"])
                        zk__data["zk__in6_cipher"] = self.state["balance", self.state["winner"]]
                        zk__data["zk__out3_cipher"], zk__priv["zk__out3_cipher_R"] = self.api.enc(uint32(2), self.state["winner"], crypto_backend="elgamal")

                        zk__data["zk__out4_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', self.state["winner"], zk__data["zk__in6_cipher"], zk__data["zk__out3_cipher"])

                        self.state["balance", self.state["winner"]] = zk__data["zk__out4_cipher"]
                        # }
                # }

                self.state["counter"] = 0

                # Serialize input values
                # {
                zk__in[uint256(zk__in_start_idx + 0)] = (1 if zk__data["zk__in0_plain"] else 0)
                zk__in[zk__in_start_idx + 1:zk__in_start_idx + 3] = zk__data["zk__in1_key_player"][0:2]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 7] = zk__data["zk__in2_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 7)] = (1 if zk__data["zk__in3_plain"] else 0)
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in4_cipher_sum"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 14] = zk__data["zk__in5_key_winner"][0:2]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 18] = zk__data["zk__in6_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 17] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 32, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [0, 32, 0, 0])
    _zk__select_winner._can_be_external = False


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
