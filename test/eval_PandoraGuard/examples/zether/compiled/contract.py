###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:43:07 06-Jan-2026   ##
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
        self.state.decl("balance", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("pending", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("vault", uint128, cipher=True, crypto_backend="ecdh-chaskey")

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

    def rollover(self, y: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(1) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 8) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 8 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 13) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 13 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_plain': bool(), 'zk__in1_key_y': PublicKeyValue(crypto_backend="elgamal"),
                    'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in4_key_y': PublicKeyValue(crypto_backend="elgamal"),
                }

                self.locals.decl("e", uint256(zk__div(block.number, self.state["EPOCH_SIZE"])))
                # if (lastrollover[y] < e) {
                #     balance[y] = balance[y] + pending[y];
                #     pending[y] = reveal(0, y);
                #     lastrollover[y] = e;
                # }
                # {
                zk__data["zk__in0_plain"] = self.state["lastrollover", y] < self.locals["e"]
                if zk__data["zk__in0_plain"]:
                    with self._scope():
                        # balance[y] = balance[y] + pending[y];
                        # {
                        zk__data["zk__in1_key_y"] = self.api.get_keystore("elgamal").getPk(y)
                        zk__data["zk__in2_cipher"] = self.state["balance", y]
                        zk__data["zk__in3_cipher"] = self.state["pending", y]
                        zk__data["zk__out0_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', y, zk__data["zk__in2_cipher"], zk__data["zk__in3_cipher"])

                        self.state["balance", y] = zk__data["zk__out0_cipher"]
                        # }

                        # pending[y] = reveal(0, y);
                        # {
                        zk__data["zk__in4_key_y"] = self.api.get_keystore("elgamal").getPk(y)
                        zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(0), y, crypto_backend="elgamal")

                        self.state["pending", y] = zk__data["zk__out1_cipher"]
                        # }

                        self.state["lastrollover", y] = self.locals["e"]
                # }

                # Serialize input values
                # {
                zk__in[uint256(zk__in_start_idx + 0)] = (1 if zk__data["zk__in0_plain"] else 0)
                zk__in[zk__in_start_idx + 1:zk__in_start_idx + 3] = zk__data["zk__in1_key_y"][0:2]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 7] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 7:zk__in_start_idx + 11] = zk__data["zk__in3_cipher"][0:4]
                zk__in[zk__in_start_idx + 11:zk__in_start_idx + 13] = zk__data["zk__in4_key_y"][0:2]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 8] = self.api.serialize_circuit_outputs(zk__data, [0, 0])
            self.api.serialize_private_inputs(zk__priv, [0])
    rollover._can_be_external = False

    def fund(self, *, wei_amount: int = 0):
        with self._function_ctx(4, wei_amount=wei_amount, name='fund') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = []
                zk__out: List[int] = [0 for _ in range(12)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 12):
                        raise RequireException("require(zk__out.length == 12) failed")
                    zk__in: List[int] = [0 for _ in range(20)]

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
        with self._function_ctx(4) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 12) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 12 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_plain': int(),
                }

                self.api.call_fct(3, self.rollover, msg.sender, zk__in, uint256(zk__in_start_idx + 5), zk__out, uint256(zk__out_start_idx + 4))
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
    _zk__fund._can_be_external = False

    def transfer(self, to: str, val: int):
        with self._function_ctx(12, name='transfer') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'val': int(), 'val_R': RandomnessValue(crypto_backend="elgamal"),
                }

                to = AddressValue(to)

                # Encrypt parameters
                zk__priv["val"] = val
                val, zk__priv["val_R"] = self.api.enc(zk__priv["val"], crypto_backend="elgamal")
                actual_params = [to, val]
                zk__out: List[int] = [0 for _ in range(29)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 29):
                        raise RequireException("require(zk__out.length == 29) failed")
                    zk__in: List[int] = [0 for _ in range(50)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = val[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__transfer, to, val, zk__in, 6, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0])

                #Generate proof
                proof = self.api.gen_proof('transfer', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('transfer', actual_params, [False, True, False, False])
    transfer._can_be_external = True

    def _zk__transfer(self, to: AddressValue, val: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(10) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_val': int(), 'zk__in0_cipher_val_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'secret4_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_val_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 29) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 29 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 44) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 44 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_val': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_cipher_val': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_key_to': PublicKeyValue(crypto_backend="elgamal"),
                    'zk__in4_cipher': CipherValue(crypto_backend="elgamal"),
                }

                self.api.call_fct(8, self.rollover, msg.sender, zk__in, uint256(zk__in_start_idx + 18), zk__out, uint256(zk__out_start_idx + 13))
                self.api.call_fct(9, self.rollover, to, zk__in, uint256(zk__in_start_idx + 31), zk__out, uint256(zk__out_start_idx + 21))
                # require(reveal(unhom(val) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_cipher_val"] = val
                zk__priv["secret0_plain_val"], zk__priv["zk__in0_cipher_val_R"] = self.api.dec(zk__data["zk__in0_cipher_val"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain_val"]) <= self.api.range_checked(zk__priv["secret2_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(val <= balance[me], all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - unhom(val));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret0_plain_val"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # pending[to] = pending[to] + reveal(val, to);
                # {
                zk__data["zk__in3_key_to"] = self.api.get_keystore("elgamal").getPk(to)
                zk__data["zk__in4_cipher"] = self.state["pending", to]
                zk__data["zk__out2_cipher_val"], zk__priv["zk__out2_cipher_val_R"] = self.api.enc(zk__priv["secret0_plain_val"], to, crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', to, zk__data["zk__in4_cipher"], zk__data["zk__out2_cipher_val"])

                self.state["pending", to] = zk__data["zk__out3_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher_val"][0:4]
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

    def burn(self, val: int):
        with self._function_ctx(6, name='burn') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                actual_params = [val]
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
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in1_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 13) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 13 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 22) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 22 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_plain_val': int(), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in2_cipher': CipherValue(crypto_backend="elgamal"),
                }

                self.api.call_fct(5, self.rollover, msg.sender, zk__in, uint256(zk__in_start_idx + 9), zk__out, uint256(zk__out_start_idx + 5))
                # require(reveal(reveal(val, me) <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_plain_val"] = val
                zk__data["zk__in1_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in1_cipher_R"] = self.api.dec(zk__data["zk__in1_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__data["zk__in0_plain_val"]) <= self.api.range_checked(zk__priv["secret0_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(val <= balance[me], all)) failed")
                # }

                # balance[me] = addhom(unhom(balance[me]) - reveal(val, me));
                # {
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret2_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret2_plain"] - zk__data["zk__in0_plain_val"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                msg.sender.transfer(val)

                # Serialize input values
                # {
                zk__in[uint256(zk__in_start_idx + 0)] = uint256(zk__data["zk__in0_plain_val"])
                zk__in[zk__in_start_idx + 1:zk__in_start_idx + 5] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 9] = zk__data["zk__in2_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 5] = self.api.serialize_circuit_outputs(zk__data, [1, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0])
    _zk__burn._can_be_external = False

    def into_vault(self, val: int):
        with self._function_ctx(10, name='into_vault') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'val': int(),
                }

                # Encrypt parameters
                zk__priv["val"] = val
                val = CipherValue(self.api.enc(zk__priv["val"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [val]
                zk__out: List[int] = [0 for _ in range(15)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 15):
                        raise RequireException("require(zk__out.length == 15) failed")
                    zk__in: List[int] = [0 for _ in range(32)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[0:1] = _tmp_key_Ecdh_Chaskey[0:1]
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[1:3] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[3:5] = val[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("val", CipherValue([val[0], val[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__into_vault, self.locals["val"], zk__in, 5, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('into_vault', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('into_vault', actual_params, [True, False, False])
    into_vault._can_be_external = True

    def _zk__into_vault(self, val: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(8) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_val': int(), 'secret1_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret3_plain': int(),
                'secret4_plain': int(), 'zk__in5_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 15) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 15 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 27) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 27 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher_val': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in1_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in4_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                    'zk__in5_cipher': CipherValue(crypto_backend="elgamal"),
                }

                self.api.call_fct(7, self.rollover, msg.sender, zk__in, uint256(zk__in_start_idx + 14), zk__out, uint256(zk__out_start_idx + 7))
                # require(reveal(val <= unhom(balance[me]), all));
                # {
                zk__data["zk__in0_cipher_val"] = val
                zk__priv["secret0_plain_val"], _ = self.api.dec(zk__data["zk__in0_cipher_val"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in1_key_sender"] = PublicKeyValue([zk__data["zk__in0_cipher_val"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret1_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(zk__priv["secret0_plain_val"]) <= self.api.range_checked(zk__priv["secret1_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(val <= balance[me], all)) failed")
                # }

                # vault[me] = vault[me] + val;
                # {
                zk__data["zk__in3_cipher"] = self.state["vault", msg.sender]
                zk__priv["secret3_plain"], _ = self.api.dec(zk__data["zk__in3_cipher"], uint128, crypto_backend="ecdh-chaskey")
                zk__data["zk__in4_key_sender"] = PublicKeyValue([zk__data["zk__in3_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out1_cipher"] = CipherValue(self.api.enc(uint128(zk__priv["secret3_plain"] + uint128(zk__priv["secret0_plain_val"])), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["vault", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[me] = addhom(unhom(balance[me]) - val);
                # {
                zk__data["zk__in5_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret4_plain"], zk__priv["zk__in5_cipher_R"] = self.api.dec(zk__data["zk__in5_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret4_plain"] - zk__priv["secret0_plain_val"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_cipher_val"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 3] = zk__data["zk__in1_key_sender"][0:1]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 7] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 7:zk__in_start_idx + 9] = zk__data["zk__in3_cipher"][0:2]
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 10] = zk__data["zk__in4_key_sender"][0:1]
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 14] = zk__data["zk__in5_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 7] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 32, 0, 128, 32, 0, 0])
    _zk__into_vault._can_be_external = False

    def from_vault(self, val: int):
        with self._function_ctx(8, name='from_vault') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'val': int(),
                }

                # Encrypt parameters
                zk__priv["val"] = val
                val = CipherValue(self.api.enc(zk__priv["val"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [val]
                zk__out: List[int] = [0 for _ in range(7)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 7):
                        raise RequireException("require(zk__out.length == 7) failed")
                    zk__in: List[int] = [0 for _ in range(18)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[0:1] = _tmp_key_Ecdh_Chaskey[0:1]
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[1:3] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[3:5] = val[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("val", CipherValue([val[0], val[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(2, self._zk__from_vault, self.locals["val"], zk__in, 5, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('from_vault', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('from_vault', actual_params, [True, False, False])
    from_vault._can_be_external = True

    def _zk__from_vault(self, val: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_val': int(), 'secret1_plain': int(), 'secret2_plain': int(), 'secret3_plain': int(),
                'zk__in6_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 7) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 7 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 13) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 13 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__out1_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher_val': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in1_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in2_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in3_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in4_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in5_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in6_cipher': CipherValue(crypto_backend="elgamal"),
                }

                # require(reveal(val <= vault[me], all));
                # {
                zk__data["zk__in0_cipher_val"] = val
                zk__priv["secret0_plain_val"], _ = self.api.dec(zk__data["zk__in0_cipher_val"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in1_key_sender"] = PublicKeyValue([zk__data["zk__in0_cipher_val"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_cipher"] = self.state["vault", msg.sender]
                zk__priv["secret1_plain"], _ = self.api.dec(zk__data["zk__in2_cipher"], uint128, crypto_backend="ecdh-chaskey")
                zk__data["zk__in3_key_sender"] = PublicKeyValue([zk__data["zk__in2_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_plain"] = bool(self.api.range_checked(uint128(zk__priv["secret0_plain_val"])) <= self.api.range_checked(zk__priv["secret1_plain"]))

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(val <= vault[me], all)) failed")
                # }

                # vault[me] = vault[me] - val;
                # {
                zk__data["zk__in4_cipher"] = self.state["vault", msg.sender]
                zk__priv["secret2_plain"], _ = self.api.dec(zk__data["zk__in4_cipher"], uint128, crypto_backend="ecdh-chaskey")
                zk__data["zk__in5_key_sender"] = PublicKeyValue([zk__data["zk__in4_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out1_cipher"] = CipherValue(self.api.enc(uint128(zk__priv["secret2_plain"] - uint128(zk__priv["secret0_plain_val"])), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["vault", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # balance[me] = addhom(unhom(balance[me]) + val);
                # {
                zk__data["zk__in6_cipher"] = self.state["balance", msg.sender]
                zk__priv["secret3_plain"], zk__priv["zk__in6_cipher_R"] = self.api.dec(zk__data["zk__in6_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(uint32(zk__priv["secret3_plain"] + zk__priv["secret0_plain_val"]), msg.sender, crypto_backend="elgamal")

                self.state["balance", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_cipher_val"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 3] = zk__data["zk__in1_key_sender"][0:1]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 5] = zk__data["zk__in2_cipher"][0:2]
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 6] = zk__data["zk__in3_key_sender"][0:1]
                zk__in[zk__in_start_idx + 6:zk__in_start_idx + 8] = zk__data["zk__in4_cipher"][0:2]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 9] = zk__data["zk__in5_key_sender"][0:1]
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 13] = zk__data["zk__in6_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 7] = self.api.serialize_circuit_outputs(zk__data, [1, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 128, 128, 32, 0, 0])
    _zk__from_vault._can_be_external = False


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
