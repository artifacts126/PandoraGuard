###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:49 06-Jan-2026   ##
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
        self.state.decl("funds", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("mean_target", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("min_target", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("max_target", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("counter", uint256)
        self.state.decl("agree_dao", bool)
        self.state.decl("coins", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("votes", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("accumulated_votes", uint32, cipher=True, crypto_backend="elgamal")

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
                    self.state["agree_dao"] = False
                ## END Simulate body

                if zk__is_ext:
                    # Deploy contract
                    self.api.deploy(actual_params, [])
    constructor._can_be_external = True

    def set_target(self, mean: int, min: int, max: int):
        with self._function_ctx(6, name='set_target') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'mean': int(), 'mean_R': RandomnessValue(crypto_backend="elgamal"), 'min': int(), 'min_R': RandomnessValue(crypto_backend="elgamal"),
                    'max': int(), 'max_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["mean"] = mean
                mean, zk__priv["mean_R"] = self.api.enc(zk__priv["mean"], crypto_backend="elgamal")
                zk__priv["min"] = min
                min, zk__priv["min_R"] = self.api.enc(zk__priv["min"], crypto_backend="elgamal")
                zk__priv["max"] = max
                max, zk__priv["max_R"] = self.api.enc(zk__priv["max"], crypto_backend="elgamal")
                actual_params = [mean, min, max]
                zk__out: List[int] = [0 for _ in range(0)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 0):
                        raise RequireException("require(zk__out.length == 0) failed")
                    zk__in: List[int] = [0 for _ in range(14)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = mean[0:4]
                    zk__in[6:10] = min[0:4]
                    zk__in[10:14] = max[0:4]
                    # }

                    # Call internal function
                    self._zk__set_target(mean, min, max)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0])

                #Generate proof
                proof = self.api.gen_proof('set_target', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('set_target', actual_params, [True, True, True, False, False])
    set_target._can_be_external = True

    def _zk__set_target(self, mean: CipherValue, min: CipherValue, max: CipherValue):
        with self._function_ctx() as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            ## BEGIN Simulate body
            with self._scope():
                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                self.state["mean_target"] = mean
                self.state["min_target"] = min
                self.state["max_target"] = max
            ## END Simulate body
    _zk__set_target._can_be_external = False

    def fund(self, *, wei_amount: int = 0):
        with self._function_ctx(3, wei_amount=wei_amount, name='fund') as zk__is_ext:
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
                    self.api.call_fct(0, self._zk__fund, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('fund', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('fund', actual_params, [False, False], wei_amount=wei_amount)
    fund._can_be_external = True

    def _zk__fund(self, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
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

                # coins[me] = addhom(unhom(coins[me]) + reveal(uint32(msg.value), me));
                # {
                zk__data["zk__in0_cipher"] = self.state["coins", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain"] = uint32(msg.value)
                zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(zk__priv["secret0_plain"] + zk__data["zk__in1_plain"]), msg.sender, crypto_backend="elgamal")

                self.state["coins", msg.sender] = zk__data["zk__out0_cipher"]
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
    _zk__fund._can_be_external = False

    def burn(self, val: int):
        with self._function_ctx(5, name='burn') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]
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
                    self.api.call_fct(0, self._zk__burn, val, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('burn', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('burn', actual_params, [False, False, False])
    burn._can_be_external = True

    def _zk__burn(self, val: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(5) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 5) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 5 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 9) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 9 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_plain_val': int(),
                    'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(coins[me]) >= reveal(val, me), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["coins", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_plain_val"] = val
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(zk__data["zk__in1_plain_val"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(coins[me] >= val, all)) failed")
                # }

                # coins[me] = addhom(unhom(coins[me]) - reveal(val, me));
                # {
                zk__data["zk__in2_cipher"] = self.state["coins", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret2_plain"] - zk__data["zk__in1_plain_val"]), msg.sender, crypto_backend="elgamal")

                self.state["coins", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                msg.sender.transfer(val)

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[uint256(zk__in_start_idx + 4)] = uint256(zk__data["zk__in1_plain_val"])
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 9] = zk__data["zk__in2_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 5] = self.api.serialize_circuit_outputs(zk__data, [1, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0])
    _zk__burn._can_be_external = False

    def buy_votes(self, vote: int):
        with self._function_ctx(12, name='buy_votes') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'vote': int(), 'vote_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["vote"] = vote
                vote, zk__priv["vote_R"] = self.api.enc(zk__priv["vote"], crypto_backend="elgamal")
                actual_params = [vote]
                zk__out: List[int] = [0 for _ in range(9)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 9):
                        raise RequireException("require(zk__out.length == 9) failed")
                    zk__in: List[int] = [0 for _ in range(22)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = vote[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__buy_votes, vote, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('buy_votes', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('buy_votes', actual_params, [True, False, False])
    buy_votes._can_be_external = True

    def _zk__buy_votes(self, vote: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(10) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_vote': int(), 'zk__in1_cipher_vote_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret7_plain': int(),
                'zk__in3_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 9) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 9 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 16) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 16 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_cipher_vote': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(unhom(coins[me]) >= unhom(vote), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["coins", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_vote"] = vote
                zk__priv["secret2_plain_vote"], zk__priv["zk__in1_cipher_vote_R"] = self.api.dec(zk__data["zk__in1_cipher_vote"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(zk__priv["secret2_plain_vote"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(coins[me] >= vote, all)) failed")
                # }

                # coins[me] = addhom(unhom(coins[me]) - unhom(vote));
                # {
                zk__data["zk__in2_cipher"] = self.state["coins", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret2_plain_vote"]), msg.sender, crypto_backend="elgamal")

                self.state["coins", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # votes[me] = addhom(unhom(votes[me]) + unhom(vote));
                # {
                zk__data["zk__in3_cipher"] = self.state["votes", msg.sender]
                zk__priv["secret7_plain"], zk__priv["zk__in3_cipher_R"] = self.api.dec(zk__data["zk__in3_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret7_plain"] + zk__priv["secret2_plain_vote"]), msg.sender, crypto_backend="elgamal")

                self.state["votes", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_vote"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in3_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 9] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 0, 32, 0, 0])
    _zk__buy_votes._can_be_external = False

    def start(self, vote: int):
        with self._function_ctx(12, name='start') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'vote': int(), 'vote_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["vote"] = vote
                vote, zk__priv["vote_R"] = self.api.enc(zk__priv["vote"], crypto_backend="elgamal")
                actual_params = [vote]
                zk__out: List[int] = [0 for _ in range(9)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 9):
                        raise RequireException("require(zk__out.length == 9) failed")
                    zk__in: List[int] = [0 for _ in range(22)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = vote[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__start, vote, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('start', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('start', actual_params, [True, False, False])
    start._can_be_external = True

    def _zk__start(self, vote: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(10) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_vote': int(), 'zk__in1_cipher_vote_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret7_plain': int(),
                'zk__in3_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 9) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 9 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 16) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 16 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in1_cipher_vote': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                # require(reveal(unhom(votes[me]) >= unhom(vote), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["votes", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_vote"] = vote
                zk__priv["secret2_plain_vote"], zk__priv["zk__in1_cipher_vote_R"] = self.api.dec(zk__data["zk__in1_cipher_vote"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(zk__priv["secret2_plain_vote"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(votes[me] >= vote, all)) failed")
                # }

                self.state["funds"] = vote
                # votes[me] = addhom(unhom(votes[me]) - unhom(vote));
                # {
                zk__data["zk__in2_cipher"] = self.state["votes", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret2_plain_vote"]), msg.sender, crypto_backend="elgamal")

                self.state["votes", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # accumulated_votes[me] = addhom(unhom(accumulated_votes[me]) + unhom(vote));
                # {
                zk__data["zk__in3_cipher"] = self.state["accumulated_votes", msg.sender]
                zk__priv["secret7_plain"], zk__priv["zk__in3_cipher_R"] = self.api.dec(zk__data["zk__in3_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret7_plain"] + zk__priv["secret2_plain_vote"]), msg.sender, crypto_backend="elgamal")

                self.state["accumulated_votes", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_vote"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in3_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 9] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 0, 32, 0, 0])
    _zk__start._can_be_external = False

    def dao(self, vote: int):
        with self._function_ctx(13, name='dao') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'vote': int(), 'vote_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["vote"] = vote
                vote, zk__priv["vote_R"] = self.api.enc(zk__priv["vote"], crypto_backend="elgamal")
                actual_params = [vote]
                zk__out: List[int] = [0 for _ in range(17)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 17):
                        raise RequireException("require(zk__out.length == 17) failed")
                    zk__in: List[int] = [0 for _ in range(28)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(self.state["admin"])
                    zk__in[2:4] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[4:8] = vote[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__dao, vote, zk__in, 8, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('dao', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('dao', actual_params, [True, False, False])
    dao._can_be_external = True

    def _zk__dao(self, vote: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(11) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_vote': int(), 'zk__in1_cipher_vote_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_vote_R': RandomnessValue(crypto_backend="elgamal"), 'secret5_plain': int(), 'zk__in3_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out3_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret8_plain': int(), 'zk__in4_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out4_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 17) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 17 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 20) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 20 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher_vote': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__out4_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_vote': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher_funds': CipherValue(crypto_backend="elgamal"),
                    'zk__in3_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender != self.state["admin"]):
                    raise RequireException("require(me != admin) failed")
                # require(reveal(unhom(votes[me]) >= unhom(vote), all));
                # {
                zk__data["zk__in0_cipher"] = self.state["votes", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_vote"] = vote
                zk__priv["secret2_plain_vote"], zk__priv["zk__in1_cipher_vote_R"] = self.api.dec(zk__data["zk__in1_cipher_vote"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain"]) >= self.api.range_checked(zk__priv["secret2_plain_vote"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(votes[me] >= vote, all)) failed")
                # }

                # funds = funds + reveal(vote, admin);
                # {
                zk__data["zk__in2_cipher_funds"] = self.state["funds"]
                zk__data["zk__out1_cipher_vote"], zk__priv["zk__out1_cipher_vote_R"] = self.api.enc(zk__priv["secret2_plain_vote"], self.state["admin"], crypto_backend="elgamal")

                zk__data["zk__out2_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', self.state["admin"], zk__data["zk__in2_cipher_funds"], zk__data["zk__out1_cipher_vote"])

                self.state["funds"] = zk__data["zk__out2_cipher"]
                # }

                # votes[me] = addhom(unhom(votes[me]) - unhom(vote));
                # {
                zk__data["zk__in3_cipher"] = self.state["votes", msg.sender]
                zk__priv["secret5_plain"], zk__priv["zk__in3_cipher_R"] = self.api.dec(zk__data["zk__in3_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out3_cipher"], zk__priv["zk__out3_cipher_R"] = self.api.enc(uint32(zk__priv["secret5_plain"] - zk__priv["secret2_plain_vote"]), msg.sender, crypto_backend="elgamal")

                self.state["votes", msg.sender] = zk__data["zk__out3_cipher"]
                # }

                # accumulated_votes[me] = addhom(unhom(accumulated_votes[me]) + unhom(vote));
                # {
                zk__data["zk__in4_cipher"] = self.state["accumulated_votes", msg.sender]
                zk__priv["secret8_plain"], zk__priv["zk__in4_cipher_R"] = self.api.dec(zk__data["zk__in4_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out4_cipher"], zk__priv["zk__out4_cipher_R"] = self.api.enc(uint32(zk__priv["secret8_plain"] + zk__priv["secret2_plain_vote"]), msg.sender, crypto_backend="elgamal")

                self.state["accumulated_votes", msg.sender] = zk__data["zk__out4_cipher"]
                # }

                self.state["counter"] += 1

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_vote"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher_funds"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in3_cipher"][0:4]
                zk__in[zk__in_start_idx + 16:zk__in_start_idx + 20] = zk__data["zk__in4_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 17] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0, 32, 0, 0, 32, 0, 0])
    _zk__dao._can_be_external = False

    def decide(self):
        with self._function_ctx(8, name='decide') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []
                zk__out: List[int] = [0 for _ in range(1)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 1):
                        raise RequireException("require(zk__out.length == 1) failed")
                    zk__in: List[int] = [0 for _ in range(19)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__decide, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('decide', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('decide', actual_params, [False, False])
    decide._can_be_external = True

    def _zk__decide(self, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(8) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_funds': int(), 'zk__in0_cipher_funds_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_min_target': int(), 'zk__in1_cipher_min_target_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain_max_target': int(), 'zk__in2_cipher_max_target_R': RandomnessValue(crypto_backend="elgamal"), 'secret6_plain_mean_target': int(), 'zk__in3_cipher_mean_target_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 1) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 1 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 17) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 17 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__in0_cipher_funds': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_min_target': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher_max_target': CipherValue(crypto_backend="elgamal"),
                    'zk__in3_cipher_mean_target': CipherValue(crypto_backend="elgamal"), 'zk__in4_plain_counter': int(),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                # require(reveal(unhom(funds) >= unhom(min_target) && unhom(funds) <= unhom(max_target) && unhom(funds) >= unhom(mean_target) * reveal(counter, me), all));
                # {
                zk__data["zk__in0_cipher_funds"] = self.state["funds"]
                zk__priv["secret0_plain_funds"], zk__priv["zk__in0_cipher_funds_R"] = self.api.dec(zk__data["zk__in0_cipher_funds"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_min_target"] = self.state["min_target"]
                zk__priv["secret2_plain_min_target"], zk__priv["zk__in1_cipher_min_target_R"] = self.api.dec(zk__data["zk__in1_cipher_min_target"], uint32, crypto_backend="elgamal")
                zk__data["zk__in2_cipher_max_target"] = self.state["max_target"]
                zk__priv["secret4_plain_max_target"], zk__priv["zk__in2_cipher_max_target_R"] = self.api.dec(zk__data["zk__in2_cipher_max_target"], uint32, crypto_backend="elgamal")
                zk__data["zk__in3_cipher_mean_target"] = self.state["mean_target"]
                zk__priv["secret6_plain_mean_target"], zk__priv["zk__in3_cipher_mean_target_R"] = self.api.dec(zk__data["zk__in3_cipher_mean_target"], uint32, crypto_backend="elgamal")
                zk__data["zk__in4_plain_counter"] = self.state["counter"]
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain_funds"]) >= self.api.range_checked(zk__priv["secret2_plain_min_target"]) and self.api.range_checked(zk__priv["secret0_plain_funds"]) <= self.api.range_checked(zk__priv["secret4_plain_max_target"]) and self.api.range_checked(uint(zk__priv["secret0_plain_funds"])) >= self.api.range_checked(uint(uint(zk__priv["secret6_plain_mean_target"]) * zk__data["zk__in4_plain_counter"])))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(funds >= min_target && funds <= max_target && funds >= mean_target * counter, all)) failed")
                # }

                self.state["agree_dao"] = True

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_funds"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_min_target"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher_max_target"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in3_cipher_mean_target"][0:4]
                zk__in[uint256(zk__in_start_idx + 16)] = uint256(zk__mod(zk__data["zk__in4_plain_counter"], bn128_scalar_field))
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 1] = self.api.serialize_circuit_outputs(zk__data, [1])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 32, 0, 32, 0])
    _zk__decide._can_be_external = False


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
