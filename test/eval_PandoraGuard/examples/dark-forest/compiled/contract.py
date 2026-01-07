###########################################
## THIS CODE WAS GENERATED AUTOMATICALLY ##
## Creation Time: 16:42:16 06-Jan-2026   ##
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


class DarkForest(ContractSimulator):
    def __init__(self, project_dir: str, user_addr: AddressValue):
        super().__init__(project_dir, user_addr, 'DarkForest')
        self.state.decl("admin", AddressValue)
        self.state.decl("planet_owner", AddressValue)
        self.state.decl("planet_location_x", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("planet_location_y", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("planet_location_z", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("planet_epoch_population", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("planet_epoch_silver", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("player_birth_place", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_location_x", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_location_y", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_location_z", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_attack_x", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_attack_y", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_attack_z", uint32, cipher=True, crypto_backend="ecdh-chaskey")
        self.state.decl("player_population", uint32, cipher=True, crypto_backend="elgamal")
        self.state.decl("player_silver", uint32, cipher=True, crypto_backend="elgamal")

    @staticmethod
    def connect(address: Union[bytes, str], user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> DarkForest:
        c = DarkForest(project_dir, AddressValue(user))
        c.api.connect(AddressValue(address))
        ContractSimulator.initialize_keys_for(user)
        return c

    @staticmethod
    def deploy(*, user: Union[str, bytes], project_dir: str = os.path.dirname(os.path.realpath(__file__))) -> DarkForest:
        c = DarkForest(project_dir, AddressValue(user))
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

    def create_or_update_planet(self, planet_ID: int, x: int, y: int):
        with self._function_ctx(7, name='create_or_update_planet') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'x': int(), 'y': int(),
                }

                # Encrypt parameters
                zk__priv["x"] = x
                x = CipherValue(self.api.enc(zk__priv["x"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                zk__priv["y"] = y
                y = CipherValue(self.api.enc(zk__priv["y"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [planet_ID, x, y]
                zk__out: List[int] = [0 for _ in range(10)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 10):
                        raise RequireException("require(zk__out.length == 10) failed")
                    zk__in: List[int] = [0 for _ in range(13)]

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
                    zk__in[3:5] = x[0:2]
                    zk__in[5:7] = y[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("x", CipherValue([x[0], x[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    self.locals.decl("y", CipherValue([y[0], y[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(3, self._zk__create_or_update_planet, planet_ID, self.locals["x"], self.locals["y"], zk__in, 7, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32, 32])

                #Generate proof
                proof = self.api.gen_proof('create_or_update_planet', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('create_or_update_planet', actual_params, [False, True, True, False, False])
    create_or_update_planet._can_be_external = True

    def _zk__create_or_update_planet(self, planet_ID: int, x: CipherValue, y: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(4) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain_x': int(), 'secret1_plain_y': int(), 'zk__out1_cipher_x_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_y_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 10) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 10 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 6) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 6 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out1_cipher_x': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher_y': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher_x': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in1_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in2_cipher_y': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in3_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                self.state["planet_owner", planet_ID] = msg.sender
                self.state["planet_location_x", planet_ID] = x
                self.state["planet_location_y", planet_ID] = y
                # planet_location_z[planet_ID] = x + y;
                # {
                zk__data["zk__in0_cipher_x"] = x
                zk__priv["secret0_plain_x"], _ = self.api.dec(zk__data["zk__in0_cipher_x"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in1_key_sender"] = PublicKeyValue([zk__data["zk__in0_cipher_x"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_cipher_y"] = y
                zk__priv["secret1_plain_y"], _ = self.api.dec(zk__data["zk__in2_cipher_y"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in3_key_sender"] = PublicKeyValue([zk__data["zk__in2_cipher_y"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret0_plain_x"] + zk__priv["secret1_plain_y"]), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["planet_location_z", planet_ID] = zk__data["zk__out0_cipher"]
                # }

                # planet_epoch_population[planet_ID] = addhom(x);
                # {
                zk__data["zk__out1_cipher_x"], zk__priv["zk__out1_cipher_x_R"] = self.api.enc(zk__priv["secret0_plain_x"], msg.sender, crypto_backend="elgamal")

                self.state["planet_epoch_population", planet_ID] = zk__data["zk__out1_cipher_x"]
                # }

                # planet_epoch_silver[planet_ID] = addhom(y);
                # {
                zk__data["zk__out2_cipher_y"], zk__priv["zk__out2_cipher_y_R"] = self.api.enc(zk__priv["secret1_plain_y"], msg.sender, crypto_backend="elgamal")

                self.state["planet_epoch_silver", planet_ID] = zk__data["zk__out2_cipher_y"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_cipher_x"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 3] = zk__data["zk__in1_key_sender"][0:1]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 5] = zk__data["zk__in2_cipher_y"][0:2]
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 6] = zk__data["zk__in3_key_sender"][0:1]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 10] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 32, 0, 0])
    _zk__create_or_update_planet._can_be_external = False

    def birth(self, place: int):
        with self._function_ctx(2, name='birth') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'place': int(),
                }

                # Encrypt parameters
                zk__priv["place"] = place
                place = CipherValue(self.api.enc(zk__priv["place"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [place]
                zk__out: List[int] = [0 for _ in range(0)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 0):
                        raise RequireException("require(zk__out.length == 0) failed")
                    zk__in: List[int] = [0 for _ in range(3)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[0:1] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[1:3] = place[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("place", CipherValue([place[0], place[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self._zk__birth(self.locals["place"])
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32])

                #Generate proof
                proof = self.api.gen_proof('birth', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('birth', actual_params, [True, False, False])
    birth._can_be_external = True

    def _zk__birth(self, place: CipherValue):
        with self._function_ctx() as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            ## BEGIN Simulate body
            with self._scope():
                if not (msg.sender != self.state["admin"]):
                    raise RequireException("require(me != admin) failed")
                self.state["player_birth_place", msg.sender] = place
            ## END Simulate body
    _zk__birth._can_be_external = False

    def move(self, distance_x: int, distance_y: int, distance_z: int):
        with self._function_ctx(4, name='move') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                actual_params = [distance_x, distance_y, distance_z]
                zk__out: List[int] = [0 for _ in range(6)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 6):
                        raise RequireException("require(zk__out.length == 6) failed")
                    zk__in: List[int] = [0 for _ in range(13)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[0:1] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Call internal function
                    self.api.call_fct(1, self._zk__move, distance_x, distance_y, distance_z, zk__in, 1, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0])

                #Generate proof
                proof = self.api.gen_proof('move', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('move', actual_params, [False, False, False, False, False])
    move._can_be_external = True

    def _zk__move(self, distance_x: int, distance_y: int, distance_z: int, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(3) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'secret1_plain': int(), 'secret2_plain': int(),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 6) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 6 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 12) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 12 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out1_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out2_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in0_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in1_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in2_plain_distance_x': int(), 'zk__in3_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in4_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                    'zk__in5_plain_distance_y': int(), 'zk__in6_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in7_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in8_plain_distance_z': int(),
                }

                if not (msg.sender != self.state["admin"]):
                    raise RequireException("require(me != admin) failed")
                # player_location_x[me] = player_birth_place[me] + reveal(distance_x, me);
                # {
                zk__data["zk__in0_cipher"] = self.state["player_birth_place", msg.sender]
                zk__priv["secret0_plain"], _ = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in1_key_sender"] = PublicKeyValue([zk__data["zk__in0_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_plain_distance_x"] = distance_x
                zk__data["zk__out0_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret0_plain"] + zk__data["zk__in2_plain_distance_x"]), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["player_location_x", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # player_location_y[me] = player_birth_place[me] + reveal(distance_y, me);
                # {
                zk__data["zk__in3_cipher"] = self.state["player_birth_place", msg.sender]
                zk__priv["secret1_plain"], _ = self.api.dec(zk__data["zk__in3_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in4_key_sender"] = PublicKeyValue([zk__data["zk__in3_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in5_plain_distance_y"] = distance_y
                zk__data["zk__out1_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret1_plain"] + zk__data["zk__in5_plain_distance_y"]), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["player_location_y", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # player_location_z[me] = player_birth_place[me] + reveal(distance_z, me);
                # {
                zk__data["zk__in6_cipher"] = self.state["player_birth_place", msg.sender]
                zk__priv["secret2_plain"], _ = self.api.dec(zk__data["zk__in6_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in7_key_sender"] = PublicKeyValue([zk__data["zk__in6_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in8_plain_distance_z"] = distance_z
                zk__data["zk__out2_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret2_plain"] + zk__data["zk__in8_plain_distance_z"]), msg.sender, crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["player_location_z", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_cipher"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 3] = zk__data["zk__in1_key_sender"][0:1]
                zk__in[uint256(zk__in_start_idx + 3)] = uint256(zk__data["zk__in2_plain_distance_x"])
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 6] = zk__data["zk__in3_cipher"][0:2]
                zk__in[zk__in_start_idx + 6:zk__in_start_idx + 7] = zk__data["zk__in4_key_sender"][0:1]
                zk__in[uint256(zk__in_start_idx + 7)] = uint256(zk__data["zk__in5_plain_distance_y"])
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 10] = zk__data["zk__in6_cipher"][0:2]
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 11] = zk__data["zk__in7_key_sender"][0:1]
                zk__in[uint256(zk__in_start_idx + 11)] = uint256(zk__data["zk__in8_plain_distance_z"])
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 6] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 32, 32])
    _zk__move._can_be_external = False

    def attack_planet(self, range_x: int, range_y: int, range_z: int):
        with self._function_ctx(10, name='attack_planet') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'range_x': int(), 'range_y': int(), 'range_z': int(),
                }

                # Encrypt parameters
                zk__priv["range_x"] = range_x
                range_x = CipherValue(self.api.enc(zk__priv["range_x"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                zk__priv["range_y"] = range_y
                range_y = CipherValue(self.api.enc(zk__priv["range_y"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                zk__priv["range_z"] = range_z
                range_z = CipherValue(self.api.enc(zk__priv["range_z"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")
                actual_params = [range_x, range_y, range_z]
                zk__out: List[int] = [0 for _ in range(6)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 6):
                        raise RequireException("require(zk__out.length == 6) failed")
                    zk__in: List[int] = [0 for _ in range(26)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[0:1] = _tmp_key_Ecdh_Chaskey[0:1]
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(self.state["admin"])
                    zk__in[1:2] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:4] = range_x[0:2]
                    zk__in[4:6] = range_y[0:2]
                    zk__in[6:8] = range_z[0:2]

                    # Copy from calldata to memory and set sender field
                    self.locals.decl("range_x", CipherValue([range_x[0], range_x[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    self.locals.decl("range_y", CipherValue([range_y[0], range_y[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    self.locals.decl("range_z", CipherValue([range_z[0], range_z[1], zk__in[0]], crypto_backend="ecdh-chaskey"))
                    # }

                    # Call internal function
                    self.api.call_fct(4, self._zk__attack_planet, self.locals["range_x"], self.locals["range_y"], self.locals["range_z"], zk__in, 8, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0, 32, 32, 32])

                #Generate proof
                proof = self.api.gen_proof('attack_planet', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('attack_planet', actual_params, [True, True, True, False, False])
    attack_planet._can_be_external = True

    def _zk__attack_planet(self, range_x: CipherValue, range_y: CipherValue, range_z: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'secret1_plain_range_x': int(), 'secret2_plain': int(), 'secret3_plain_range_y': int(),
                'secret4_plain': int(), 'secret5_plain_range_z': int(),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 6) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 6 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out1_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__out2_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in0_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in1_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in2_cipher_range_x': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in3_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in4_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in5_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in6_cipher_range_y': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in7_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in8_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in9_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in10_cipher_range_z': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in11_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                if not (msg.sender != self.state["admin"]):
                    raise RequireException("require(me != admin) failed")
                # player_attack_x[me] = reveal(player_location_x[me] + range_x, admin);
                # {
                zk__data["zk__in0_cipher"] = self.state["player_location_x", msg.sender]
                zk__priv["secret0_plain"], _ = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in1_key_sender"] = PublicKeyValue([zk__data["zk__in0_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_cipher_range_x"] = range_x
                zk__priv["secret1_plain_range_x"], _ = self.api.dec(zk__data["zk__in2_cipher_range_x"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in3_key_sender"] = PublicKeyValue([zk__data["zk__in2_cipher_range_x"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret0_plain"] + zk__priv["secret1_plain_range_x"]), self.state["admin"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["player_attack_x", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # player_attack_y[me] = reveal(player_location_y[me] + range_y, admin);
                # {
                zk__data["zk__in4_cipher"] = self.state["player_location_y", msg.sender]
                zk__priv["secret2_plain"], _ = self.api.dec(zk__data["zk__in4_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in5_key_sender"] = PublicKeyValue([zk__data["zk__in4_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in6_cipher_range_y"] = range_y
                zk__priv["secret3_plain_range_y"], _ = self.api.dec(zk__data["zk__in6_cipher_range_y"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in7_key_sender"] = PublicKeyValue([zk__data["zk__in6_cipher_range_y"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out1_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret2_plain"] + zk__priv["secret3_plain_range_y"]), self.state["admin"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["player_attack_y", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # player_attack_z[me] = reveal(player_location_z[me] + range_z, admin);
                # {
                zk__data["zk__in8_cipher"] = self.state["player_location_z", msg.sender]
                zk__priv["secret4_plain"], _ = self.api.dec(zk__data["zk__in8_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in9_key_sender"] = PublicKeyValue([zk__data["zk__in8_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in10_cipher_range_z"] = range_z
                zk__priv["secret5_plain_range_z"], _ = self.api.dec(zk__data["zk__in10_cipher_range_z"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in11_key_sender"] = PublicKeyValue([zk__data["zk__in10_cipher_range_z"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out2_cipher"] = CipherValue(self.api.enc(uint32(zk__priv["secret4_plain"] + zk__priv["secret5_plain_range_z"]), self.state["admin"], crypto_backend="ecdh-chaskey")[0][:-1] + (self.api.get_my_pk("ecdh-chaskey")[0], ), crypto_backend="ecdh-chaskey")

                self.state["player_attack_z", msg.sender] = zk__data["zk__out2_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_cipher"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 3] = zk__data["zk__in1_key_sender"][0:1]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 5] = zk__data["zk__in2_cipher_range_x"][0:2]
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 6] = zk__data["zk__in3_key_sender"][0:1]
                zk__in[zk__in_start_idx + 6:zk__in_start_idx + 8] = zk__data["zk__in4_cipher"][0:2]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 9] = zk__data["zk__in5_key_sender"][0:1]
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 11] = zk__data["zk__in6_cipher_range_y"][0:2]
                zk__in[zk__in_start_idx + 11:zk__in_start_idx + 12] = zk__data["zk__in7_key_sender"][0:1]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 14] = zk__data["zk__in8_cipher"][0:2]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 15] = zk__data["zk__in9_key_sender"][0:1]
                zk__in[zk__in_start_idx + 15:zk__in_start_idx + 17] = zk__data["zk__in10_cipher_range_z"][0:2]
                zk__in[zk__in_start_idx + 17:zk__in_start_idx + 18] = zk__data["zk__in11_key_sender"][0:1]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 6] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 32, 32, 32, 32, 32])
    _zk__attack_planet._can_be_external = False

    def confirm_attack(self, planet_ID: int, player: str):
        with self._function_ctx(7, name='confirm_attack') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'glob_sk_Ecdh_Chaskey__me': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                player = AddressValue(player)

                actual_params = [planet_ID, player]
                zk__out: List[int] = [0 for _ in range(1)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    zk__priv["glob_sk_Ecdh_Chaskey__me"] = self.api.get_my_sk("ecdh-chaskey")
                    if not (len(zk__out) == 1):
                        raise RequireException("require(zk__out.length == 1) failed")
                    zk__in: List[int] = [0 for _ in range(19)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Ecdh_Chaskey = self.api.get_keystore("ecdh-chaskey").getPk(msg.sender)
                    zk__in[0:1] = _tmp_key_Ecdh_Chaskey[0:1]
                    # }

                    # Call internal function
                    self.api.call_fct(1, self._zk__confirm_attack, planet_ID, player, zk__in, 1, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [0])

                #Generate proof
                proof = self.api.gen_proof('confirm_attack', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('confirm_attack', actual_params, [False, False, False, False])
    confirm_attack._can_be_external = True

    def _zk__confirm_attack(self, planet_ID: int, player: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'secret1_plain': int(), 'secret2_plain': int(), 'secret3_plain': int(),
                'secret4_plain': int(), 'secret5_plain': int(),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 1) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 1 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 18) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 18 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_plain': bool(), 'zk__in0_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in1_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in2_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in3_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in4_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in5_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in6_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in7_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in8_cipher': CipherValue(crypto_backend="ecdh-chaskey"), 'zk__in9_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"), 'zk__in10_cipher': CipherValue(crypto_backend="ecdh-chaskey"),
                    'zk__in11_key_sender': PublicKeyValue(crypto_backend="ecdh-chaskey"),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                # require(reveal(player_attack_x[player] == planet_location_x[planet_ID] && player_attack_y[player] == planet_location_y[planet_ID] && player_attack_z[player] == planet_location_z[planet_ID], all));
                # {
                zk__data["zk__in0_cipher"] = self.state["player_attack_x", player]
                zk__priv["secret0_plain"], _ = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in1_key_sender"] = PublicKeyValue([zk__data["zk__in0_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in2_cipher"] = self.state["planet_location_x", planet_ID]
                zk__priv["secret1_plain"], _ = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in3_key_sender"] = PublicKeyValue([zk__data["zk__in2_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in4_cipher"] = self.state["player_attack_y", player]
                zk__priv["secret2_plain"], _ = self.api.dec(zk__data["zk__in4_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in5_key_sender"] = PublicKeyValue([zk__data["zk__in4_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in6_cipher"] = self.state["planet_location_y", planet_ID]
                zk__priv["secret3_plain"], _ = self.api.dec(zk__data["zk__in6_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in7_key_sender"] = PublicKeyValue([zk__data["zk__in6_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in8_cipher"] = self.state["player_attack_z", player]
                zk__priv["secret4_plain"], _ = self.api.dec(zk__data["zk__in8_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in9_key_sender"] = PublicKeyValue([zk__data["zk__in8_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__in10_cipher"] = self.state["planet_location_z", planet_ID]
                zk__priv["secret5_plain"], _ = self.api.dec(zk__data["zk__in10_cipher"], uint32, crypto_backend="ecdh-chaskey")
                zk__data["zk__in11_key_sender"] = PublicKeyValue([zk__data["zk__in10_cipher"][2]], crypto_backend="ecdh-chaskey")
                zk__data["zk__out0_plain"] = bool(zk__priv["secret0_plain"] == zk__priv["secret1_plain"] and zk__priv["secret2_plain"] == zk__priv["secret3_plain"] and zk__priv["secret4_plain"] == zk__priv["secret5_plain"])

                if not (zk__data["zk__out0_plain"]):
                    raise RequireException("require(reveal(player_attack_x[player] == planet_location_x[planet_ID] && player_attack_y[player] == planet_location_y[planet_ID] && player_attack_z[player] == planet_location_z[planet_ID], all)) failed")
                # }

                self.state["planet_owner", planet_ID] = player

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_cipher"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 3] = zk__data["zk__in1_key_sender"][0:1]
                zk__in[zk__in_start_idx + 3:zk__in_start_idx + 5] = zk__data["zk__in2_cipher"][0:2]
                zk__in[zk__in_start_idx + 5:zk__in_start_idx + 6] = zk__data["zk__in3_key_sender"][0:1]
                zk__in[zk__in_start_idx + 6:zk__in_start_idx + 8] = zk__data["zk__in4_cipher"][0:2]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 9] = zk__data["zk__in5_key_sender"][0:1]
                zk__in[zk__in_start_idx + 9:zk__in_start_idx + 11] = zk__data["zk__in6_cipher"][0:2]
                zk__in[zk__in_start_idx + 11:zk__in_start_idx + 12] = zk__data["zk__in7_key_sender"][0:1]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 14] = zk__data["zk__in8_cipher"][0:2]
                zk__in[zk__in_start_idx + 14:zk__in_start_idx + 15] = zk__data["zk__in9_key_sender"][0:1]
                zk__in[zk__in_start_idx + 15:zk__in_start_idx + 17] = zk__data["zk__in10_cipher"][0:2]
                zk__in[zk__in_start_idx + 17:zk__in_start_idx + 18] = zk__data["zk__in11_key_sender"][0:1]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 1] = self.api.serialize_circuit_outputs(zk__data, [1])
            self.api.serialize_private_inputs(zk__priv, [32, 32, 32, 32, 32, 32])
    _zk__confirm_attack._can_be_external = False

    def epoch_add_sources(self, planet_ID: int, player: str):
        with self._function_ctx(6, name='epoch_add_sources') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                player = AddressValue(player)

                actual_params = [planet_ID, player]
                zk__out: List[int] = [0 for _ in range(16)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 16):
                        raise RequireException("require(zk__out.length == 16) failed")
                    zk__in: List[int] = [0 for _ in range(22)]

                    # Request static public keys
                    # {
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Call internal function
                    self.api.call_fct(0, self._zk__epoch_add_sources, planet_ID, player, zk__in, 2, zk__out, 0)
                ## END Simulate body

                #Generate proof
                proof = self.api.gen_proof('epoch_add_sources', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('epoch_add_sources', actual_params, [False, False, False, False])
    epoch_add_sources._can_be_external = True

    def _zk__epoch_add_sources(self, planet_ID: int, player: AddressValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(6) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret3_plain': int(),
                'zk__in5_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out2_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 16) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 16 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 20) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 20 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out3_cipher': CipherValue(crypto_backend="elgamal"),
                    'zk__in0_key_player': PublicKeyValue(crypto_backend="elgamal"), 'zk__in1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_key_player': PublicKeyValue(crypto_backend="elgamal"),
                    'zk__in4_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in5_cipher': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender == self.state["admin"]):
                    raise RequireException("require(me == admin) failed")
                # player_population[player] = player_population[player] + reveal(planet_epoch_population[planet_ID], player);
                # {
                zk__data["zk__in0_key_player"] = self.api.get_keystore("elgamal").getPk(player)
                zk__data["zk__in1_cipher"] = self.state["player_population", player]
                zk__data["zk__in2_cipher"] = self.state["planet_epoch_population", planet_ID]
                zk__priv["secret0_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(zk__priv["secret0_plain"], player, crypto_backend="elgamal")

                zk__data["zk__out1_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', player, zk__data["zk__in1_cipher"], zk__data["zk__out0_cipher"])

                self.state["player_population", player] = zk__data["zk__out1_cipher"]
                # }

                # player_silver[player] = player_silver[player] + reveal(planet_epoch_silver[planet_ID], player);
                # {
                zk__data["zk__in3_key_player"] = self.api.get_keystore("elgamal").getPk(player)
                zk__data["zk__in4_cipher"] = self.state["player_silver", player]
                zk__data["zk__in5_cipher"] = self.state["planet_epoch_silver", planet_ID]
                zk__priv["secret3_plain"], zk__priv["zk__in5_cipher_R"] = self.api.dec(zk__data["zk__in5_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__out2_cipher"], zk__priv["zk__out2_cipher_R"] = self.api.enc(zk__priv["secret3_plain"], player, crypto_backend="elgamal")

                zk__data["zk__out3_cipher"] = self.api.do_homomorphic_op('+', 'elgamal', player, zk__data["zk__in4_cipher"], zk__data["zk__out2_cipher"])

                self.state["player_silver", player] = zk__data["zk__out3_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 2] = zk__data["zk__in0_key_player"][0:2]
                zk__in[zk__in_start_idx + 2:zk__in_start_idx + 6] = zk__data["zk__in1_cipher"][0:4]
                zk__in[zk__in_start_idx + 6:zk__in_start_idx + 10] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 10:zk__in_start_idx + 12] = zk__data["zk__in3_key_player"][0:2]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in4_cipher"][0:4]
                zk__in[zk__in_start_idx + 16:zk__in_start_idx + 20] = zk__data["zk__in5_cipher"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 16] = self.api.serialize_circuit_outputs(zk__data, [0, 0, 0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 0, 32, 0, 0])
    _zk__epoch_add_sources._can_be_external = False

    def buy_sources(self, population: int, silver: int):
        with self._function_ctx(14, name='buy_sources') as zk__is_ext:
            with time_measure("transaction_full", skip=not zk__is_ext):
                assert zk__is_ext
                msg, block, tx = self.api.get_special_variables()
                now = block.timestamp

                zk__priv: Dict[str, Any] = {
                    'population': int(), 'population_R': RandomnessValue(crypto_backend="elgamal"), 'silver': int(), 'silver_R': RandomnessValue(crypto_backend="elgamal"),
                }

                # Encrypt parameters
                zk__priv["population"] = population
                population, zk__priv["population_R"] = self.api.enc(zk__priv["population"], crypto_backend="elgamal")
                zk__priv["silver"] = silver
                silver, zk__priv["silver_R"] = self.api.enc(zk__priv["silver"], crypto_backend="elgamal")
                actual_params = [population, silver]
                zk__out: List[int] = [0 for _ in range(8)]
                actual_params.append(zk__out)

                ## BEGIN Simulate body
                with self._scope():
                    if not (len(zk__out) == 8):
                        raise RequireException("require(zk__out.length == 8) failed")
                    zk__in: List[int] = [0 for _ in range(26)]

                    # Request static public keys
                    # {
                    _tmp_key_Ecdh_Chaskey: PublicKeyValue = PublicKeyValue(crypto_backend="ecdh-chaskey")
                    _tmp_key_Elgamal: PublicKeyValue = PublicKeyValue(crypto_backend="elgamal")
                    _tmp_key_Elgamal = self.api.get_keystore("elgamal").getPk(msg.sender)
                    zk__in[0:2] = _tmp_key_Elgamal[0:2]
                    # }

                    # Backup private arguments for verification
                    # {
                    zk__in[2:6] = population[0:4]
                    zk__in[6:10] = silver[0:4]
                    # }

                    # Call internal function
                    self.api.call_fct(4, self._zk__buy_sources, population, silver, zk__in, 10, zk__out, 0)
                ## END Simulate body

                # Serialize circuit outputs and/or secret circuit inputs
                self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0])

                #Generate proof
                proof = self.api.gen_proof('buy_sources', zk__in, zk__out)
                actual_params.append(proof)

                # Invoke public transaction
                return self.api.transact('buy_sources', actual_params, [True, True, False, False])
    buy_sources._can_be_external = True

    def _zk__buy_sources(self, population: CipherValue, silver: CipherValue, zk__in: List[int], zk__in_start_idx: int, zk__out: List[int], zk__out_start_idx: int):
        with self._function_ctx(10) as zk__is_ext:
            assert not zk__is_ext

            msg, block, tx = self.api.get_special_variables()
            now = block.timestamp

            zk__priv: Dict[str, Any] = {
                'secret0_plain': int(), 'zk__in0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret2_plain_population': int(), 'zk__in1_cipher_population_R': RandomnessValue(crypto_backend="elgamal"),
                'zk__out0_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret5_plain': int(), 'zk__in2_cipher_R': RandomnessValue(crypto_backend="elgamal"), 'secret7_plain_silver': int(),
                'zk__in3_cipher_silver_R': RandomnessValue(crypto_backend="elgamal"), 'zk__out1_cipher_R': RandomnessValue(crypto_backend="elgamal"),
            }

            ## BEGIN Simulate body
            with self._scope():
                if not (uint256(zk__out_start_idx + 8) <= len(zk__out)):
                    raise RequireException("require(zk__out_start_idx + 8 <= zk__out.length) failed")
                if not (uint256(zk__in_start_idx + 16) <= len(zk__in)):
                    raise RequireException("require(zk__in_start_idx + 16 <= zk__in.length) failed")
                zk__data: Dict = {
                    'zk__out0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__out1_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in0_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in1_cipher_population': CipherValue(crypto_backend="elgamal"),
                    'zk__in2_cipher': CipherValue(crypto_backend="elgamal"), 'zk__in3_cipher_silver': CipherValue(crypto_backend="elgamal"),
                }

                if not (msg.sender != self.state["admin"]):
                    raise RequireException("require(me != admin) failed")
                # player_population[me] = addhom(unhom(player_population[me]) + unhom(population));
                # {
                zk__data["zk__in0_cipher"] = self.state["player_population", msg.sender]
                zk__priv["secret0_plain"], zk__priv["zk__in0_cipher_R"] = self.api.dec(zk__data["zk__in0_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in1_cipher_population"] = population
                zk__priv["secret2_plain_population"], zk__priv["zk__in1_cipher_population_R"] = self.api.dec(zk__data["zk__in1_cipher_population"], uint32, crypto_backend="elgamal")
                zk__data["zk__out0_cipher"], zk__priv["zk__out0_cipher_R"] = self.api.enc(uint32(zk__priv["secret0_plain"] + zk__priv["secret2_plain_population"]), msg.sender, crypto_backend="elgamal")

                self.state["player_population", msg.sender] = zk__data["zk__out0_cipher"]
                # }

                # player_silver[me] = addhom(unhom(player_silver[me]) + unhom(silver));
                # {
                zk__data["zk__in2_cipher"] = self.state["player_silver", msg.sender]
                zk__priv["secret5_plain"], zk__priv["zk__in2_cipher_R"] = self.api.dec(zk__data["zk__in2_cipher"], uint32, crypto_backend="elgamal")
                zk__data["zk__in3_cipher_silver"] = silver
                zk__priv["secret7_plain_silver"], zk__priv["zk__in3_cipher_silver_R"] = self.api.dec(zk__data["zk__in3_cipher_silver"], uint32, crypto_backend="elgamal")
                zk__data["zk__out1_cipher"], zk__priv["zk__out1_cipher_R"] = self.api.enc(uint32(zk__priv["secret5_plain"] + zk__priv["secret7_plain_silver"]), msg.sender, crypto_backend="elgamal")

                self.state["player_silver", msg.sender] = zk__data["zk__out1_cipher"]
                # }

                # Serialize input values
                # {
                zk__in[zk__in_start_idx + 0:zk__in_start_idx + 4] = zk__data["zk__in0_cipher"][0:4]
                zk__in[zk__in_start_idx + 4:zk__in_start_idx + 8] = zk__data["zk__in1_cipher_population"][0:4]
                zk__in[zk__in_start_idx + 8:zk__in_start_idx + 12] = zk__data["zk__in2_cipher"][0:4]
                zk__in[zk__in_start_idx + 12:zk__in_start_idx + 16] = zk__data["zk__in3_cipher_silver"][0:4]
                # }
            ## END Simulate body

            # Serialize circuit outputs and/or secret circuit inputs
            zk__out[zk__out_start_idx:zk__out_start_idx + 8] = self.api.serialize_circuit_outputs(zk__data, [0, 0])
            self.api.serialize_private_inputs(zk__priv, [32, 0, 32, 0, 0, 32, 0, 32, 0, 0])
    _zk__buy_sources._can_be_external = False


def deploy(*, user: Union[None, bytes, str] = None) -> DarkForest:
    user = me if user is None else user
    return DarkForest.deploy(user=user)


def connect(address: Union[bytes, str], user: Union[None, bytes, str] = None) -> DarkForest:
    user = me if user is None else user
    return DarkForest.connect(address, user=user)


def create_dummy_accounts(count: int) -> Union[str, Tuple[str, ...]]:
    return ContractSimulator.create_dummy_accounts(count)


def help(val=None):
    if val is None:
        import sys
        ContractSimulator.help(sys.modules[__name__], DarkForest, 'DarkForest')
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
