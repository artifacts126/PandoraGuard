pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_DarkForest_create_or_update_planet.sol";
import "./zk__Verify_DarkForest_birth.sol";
import "./zk__Verify_DarkForest_move.sol";
import "./zk__Verify_DarkForest_attack_planet.sol";
import "./zk__Verify_DarkForest_confirm_attack.sol";
import "./zk__Verify_DarkForest_epoch_add_sources.sol";
import "./zk__Verify_DarkForest_buy_sources.sol";

contract DarkForest {
    struct zk__data_create_or_update_planet {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher_x;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_y;
        uint[3]/*uint32@me*/  zk__out0_cipher;
        uint[3]/*uint32@me*/  zk__in0_cipher_x;
        uint[3]/*uint32@me*/  zk__in2_cipher_y;
        uint[1]  zk__in1_key_sender;
        uint[1]  zk__in3_key_sender;
    }

    struct zk__data_move {
        uint[3]/*uint32@me*/  zk__out0_cipher;
        uint[3]/*uint32@me*/  zk__out1_cipher;
        uint[3]/*uint32@me*/  zk__out2_cipher;
        uint[3]/*uint32@x*/  zk__in0_cipher;
        uint[3]/*uint32@x*/  zk__in3_cipher;
        uint[3]/*uint32@x*/  zk__in6_cipher;
        uint[1]  zk__in1_key_sender;
        uint[1]  zk__in4_key_sender;
        uint[1]  zk__in7_key_sender;
        uint32  zk__in2_plain_distance_x;
        uint32  zk__in5_plain_distance_y;
        uint32  zk__in8_plain_distance_z;
    }

    struct zk__data_attack_planet {
        uint[3]/*uint32@me*/  zk__out0_cipher;
        uint[3]/*uint32@me*/  zk__out1_cipher;
        uint[3]/*uint32@me*/  zk__out2_cipher;
        uint[3]/*uint32@x*/  zk__in0_cipher;
        uint[3]/*uint32@me*/  zk__in2_cipher_range_x;
        uint[3]/*uint32@x*/  zk__in4_cipher;
        uint[3]/*uint32@me*/  zk__in6_cipher_range_y;
        uint[3]/*uint32@x*/  zk__in8_cipher;
        uint[3]/*uint32@me*/  zk__in10_cipher_range_z;
        uint[1]  zk__in1_key_sender;
        uint[1]  zk__in3_key_sender;
        uint[1]  zk__in5_key_sender;
        uint[1]  zk__in7_key_sender;
        uint[1]  zk__in9_key_sender;
        uint[1]  zk__in11_key_sender;
    }

    struct zk__data_confirm_attack {
        uint[3]/*uint32@admin*/  zk__in0_cipher;
        uint[3]/*uint32@admin*/  zk__in2_cipher;
        uint[3]/*uint32@admin*/  zk__in4_cipher;
        uint[3]/*uint32@admin*/  zk__in6_cipher;
        uint[3]/*uint32@admin*/  zk__in8_cipher;
        uint[3]/*uint32@admin*/  zk__in10_cipher;
        uint[1]  zk__in1_key_sender;
        uint[1]  zk__in3_key_sender;
        uint[1]  zk__in5_key_sender;
        uint[1]  zk__in7_key_sender;
        uint[1]  zk__in9_key_sender;
        uint[1]  zk__in11_key_sender;
        bool  zk__out0_plain;
    }

    struct zk__data_epoch_add_sources {
        uint[4]/*uint32@admin<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__out1_cipher;
        uint[4]/*uint32@admin<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@admin<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[4]/*uint32@admin<+>*/  zk__in5_cipher;
        uint[2]  zk__in0_key_player;
        uint[2]  zk__in3_key_player;
    }

    struct zk__data_buy_sources {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_population;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@me<+>*/  zk__in3_cipher_silver;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_DarkForest_create_or_update_planet public constant zk__Verify_DarkForest_create_or_update_planet_inst = zk__Verify_DarkForest_create_or_update_planet(address(0));
    zk__Verify_DarkForest_birth public constant zk__Verify_DarkForest_birth_inst = zk__Verify_DarkForest_birth(address(0));
    zk__Verify_DarkForest_move public constant zk__Verify_DarkForest_move_inst = zk__Verify_DarkForest_move(address(0));
    zk__Verify_DarkForest_attack_planet public constant zk__Verify_DarkForest_attack_planet_inst = zk__Verify_DarkForest_attack_planet(address(0));
    zk__Verify_DarkForest_confirm_attack public constant zk__Verify_DarkForest_confirm_attack_inst = zk__Verify_DarkForest_confirm_attack(address(0));
    zk__Verify_DarkForest_epoch_add_sources public constant zk__Verify_DarkForest_epoch_add_sources_inst = zk__Verify_DarkForest_epoch_add_sources(address(0));
    zk__Verify_DarkForest_buy_sources public constant zk__Verify_DarkForest_buy_sources_inst = zk__Verify_DarkForest_buy_sources(address(0));

    // User state variables
    address public admin;
    mapping(uint => address) public planet_owner;
    mapping(uint => uint[3]/*uint32@admin*/) public planet_location_x;
    mapping(uint => uint[3]/*uint32@admin*/) public planet_location_y;
    mapping(uint => uint[3]/*uint32@admin*/) public planet_location_z;
    mapping(uint => uint[4]/*uint32@admin<+>*/) public planet_epoch_population;
    mapping(uint => uint[4]/*uint32@admin<+>*/) public planet_epoch_silver;
    mapping(address/*!x*/ => uint[3]/*uint32@x*/) public player_birth_place;
    mapping(address/*!x*/ => uint[3]/*uint32@x*/) public player_location_x;
    mapping(address/*!x*/ => uint[3]/*uint32@x*/) public player_location_y;
    mapping(address/*!x*/ => uint[3]/*uint32@x*/) public player_location_z;
    mapping(address => uint[3]/*uint32@admin*/) public player_attack_x;
    mapping(address => uint[3]/*uint32@admin*/) public player_attack_y;
    mapping(address => uint[3]/*uint32@admin*/) public player_attack_z;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public player_population;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public player_silver;

    constructor() public {
        admin = msg.sender;
    }

    function create_or_update_planet(uint32 planet_ID, uint[3]/*uint32@me*/ calldata x, uint[3]/*uint32@me*/ calldata y, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 10);
        uint[] memory zk__in = new uint[](13);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[1] = _tmp_key_Elgamal[0];
            zk__in[2] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            zk__in[3] = x[0];
            zk__in[4] = x[1];
            zk__in[5] = y[0];
            zk__in[6] = y[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory x = [x[0], x[1], zk__in[0]];
            uint[3]/*uint32@me*/ memory y = [y[0], y[1], zk__in[0]];
        // }

        // Call internal function
        _zk__create_or_update_planet(planet_ID, x, y, zk__in, 7, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_DarkForest_create_or_update_planet_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__create_or_update_planet(uint32 planet_ID, uint[3]/*uint32@me*/ memory x, uint[3]/*uint32@me*/ memory y, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 10 <= zk__out.length);
        require(zk__in_start_idx + 6 <= zk__in.length);
        zk__data_create_or_update_planet memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_cipher[0] = zk__out[zk__out_start_idx + 0];
            zk__data.zk__out0_cipher[1] = zk__out[zk__out_start_idx + 1];
            zk__data.zk__out0_cipher[2] = zk__in[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher_x[zk__i] = zk__out[zk__out_start_idx + 2 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_y[zk__i] = zk__out[zk__out_start_idx + 6 + zk__i];
            }
        // }

        require(msg.sender == admin);
        planet_owner[planet_ID] = msg.sender;
        planet_location_x[planet_ID] = x;
        planet_location_y[planet_ID] = y;
        // planet_location_z[planet_ID] = x + y;
        // {
            zk__data.zk__in0_cipher_x = x;
            zk__data.zk__in1_key_sender = [zk__data.zk__in0_cipher_x[2]];
            zk__data.zk__in2_cipher_y = y;
            zk__data.zk__in3_key_sender = [zk__data.zk__in2_cipher_y[2]];
            planet_location_z[planet_ID] = zk__data.zk__out0_cipher;
        // }

        // planet_epoch_population[planet_ID] = addhom(x);
        // {
            planet_epoch_population[planet_ID] = zk__data.zk__out1_cipher_x;
        // }

        // planet_epoch_silver[planet_ID] = addhom(y);
        // {
            planet_epoch_silver[planet_ID] = zk__data.zk__out2_cipher_y;
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_cipher_x[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_cipher_x[1];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_sender[0];
            zk__in[zk__in_start_idx + 3] = zk__data.zk__in2_cipher_y[0];
            zk__in[zk__in_start_idx + 4] = zk__data.zk__in2_cipher_y[1];
            zk__in[zk__in_start_idx + 5] = zk__data.zk__in3_key_sender[0];
        // }
    }

    function birth(uint[3]/*uint32@me*/ calldata place, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 0);
        uint[] memory zk__in = new uint[](3);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
        // }

        // Backup private arguments for verification
        // {
            zk__in[1] = place[0];
            zk__in[2] = place[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory place = [place[0], place[1], zk__in[0]];
        // }

        // Call internal function
        _zk__birth(place);

        // Verify zk proof of execution
        zk__Verify_DarkForest_birth_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__birth(uint[3]/*uint32@me*/ memory place) internal {
        require(msg.sender != admin);
        player_birth_place[msg.sender] = place;
    }

    function move(uint32 distance_x, uint32 distance_y, uint32 distance_z, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 6);
        uint[] memory zk__in = new uint[](13);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
        // }

        // Call internal function
        _zk__move(distance_x, distance_y, distance_z, zk__in, 1, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_DarkForest_move_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__move(uint32 distance_x, uint32 distance_y, uint32 distance_z, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 6 <= zk__out.length);
        require(zk__in_start_idx + 12 <= zk__in.length);
        zk__data_move memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_cipher[0] = zk__out[zk__out_start_idx + 0];
            zk__data.zk__out0_cipher[1] = zk__out[zk__out_start_idx + 1];
            zk__data.zk__out0_cipher[2] = zk__in[0];
            zk__data.zk__out1_cipher[0] = zk__out[zk__out_start_idx + 2];
            zk__data.zk__out1_cipher[1] = zk__out[zk__out_start_idx + 3];
            zk__data.zk__out1_cipher[2] = zk__in[0];
            zk__data.zk__out2_cipher[0] = zk__out[zk__out_start_idx + 4];
            zk__data.zk__out2_cipher[1] = zk__out[zk__out_start_idx + 5];
            zk__data.zk__out2_cipher[2] = zk__in[0];
        // }

        require(msg.sender != admin);
        // player_location_x[me] = player_birth_place[me] + reveal(distance_x, me);
        // {
            zk__data.zk__in0_cipher = player_birth_place[msg.sender];
            zk__data.zk__in1_key_sender = [zk__data.zk__in0_cipher[2]];
            zk__data.zk__in2_plain_distance_x = distance_x;
            player_location_x[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // player_location_y[me] = player_birth_place[me] + reveal(distance_y, me);
        // {
            zk__data.zk__in3_cipher = player_birth_place[msg.sender];
            zk__data.zk__in4_key_sender = [zk__data.zk__in3_cipher[2]];
            zk__data.zk__in5_plain_distance_y = distance_y;
            player_location_y[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // player_location_z[me] = player_birth_place[me] + reveal(distance_z, me);
        // {
            zk__data.zk__in6_cipher = player_birth_place[msg.sender];
            zk__data.zk__in7_key_sender = [zk__data.zk__in6_cipher[2]];
            zk__data.zk__in8_plain_distance_z = distance_z;
            player_location_z[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_cipher[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_cipher[1];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_sender[0];
            zk__in[zk__in_start_idx + 3] = uint(zk__data.zk__in2_plain_distance_x);
            zk__in[zk__in_start_idx + 4] = zk__data.zk__in3_cipher[0];
            zk__in[zk__in_start_idx + 5] = zk__data.zk__in3_cipher[1];
            zk__in[zk__in_start_idx + 6] = zk__data.zk__in4_key_sender[0];
            zk__in[zk__in_start_idx + 7] = uint(zk__data.zk__in5_plain_distance_y);
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in6_cipher[0];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in6_cipher[1];
            zk__in[zk__in_start_idx + 10] = zk__data.zk__in7_key_sender[0];
            zk__in[zk__in_start_idx + 11] = uint(zk__data.zk__in8_plain_distance_z);
        // }
    }

    function attack_planet(uint[3]/*uint32@me*/ calldata range_x, uint[3]/*uint32@me*/ calldata range_y, uint[3]/*uint32@me*/ calldata range_z, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 6);
        uint[] memory zk__in = new uint[](26);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(admin);
            zk__in[1] = _tmp_key_Ecdh_Chaskey[0];
        // }

        // Backup private arguments for verification
        // {
            zk__in[2] = range_x[0];
            zk__in[3] = range_x[1];
            zk__in[4] = range_y[0];
            zk__in[5] = range_y[1];
            zk__in[6] = range_z[0];
            zk__in[7] = range_z[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory range_x = [range_x[0], range_x[1], zk__in[0]];
            uint[3]/*uint32@me*/ memory range_y = [range_y[0], range_y[1], zk__in[0]];
            uint[3]/*uint32@me*/ memory range_z = [range_z[0], range_z[1], zk__in[0]];
        // }

        // Call internal function
        _zk__attack_planet(range_x, range_y, range_z, zk__in, 8, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_DarkForest_attack_planet_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__attack_planet(uint[3]/*uint32@me*/ memory range_x, uint[3]/*uint32@me*/ memory range_y, uint[3]/*uint32@me*/ memory range_z, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 6 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_attack_planet memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_cipher[0] = zk__out[zk__out_start_idx + 0];
            zk__data.zk__out0_cipher[1] = zk__out[zk__out_start_idx + 1];
            zk__data.zk__out0_cipher[2] = zk__in[0];
            zk__data.zk__out1_cipher[0] = zk__out[zk__out_start_idx + 2];
            zk__data.zk__out1_cipher[1] = zk__out[zk__out_start_idx + 3];
            zk__data.zk__out1_cipher[2] = zk__in[0];
            zk__data.zk__out2_cipher[0] = zk__out[zk__out_start_idx + 4];
            zk__data.zk__out2_cipher[1] = zk__out[zk__out_start_idx + 5];
            zk__data.zk__out2_cipher[2] = zk__in[0];
        // }

        require(msg.sender != admin);
        // player_attack_x[me] = reveal(player_location_x[me] + range_x, admin);
        // {
            zk__data.zk__in0_cipher = player_location_x[msg.sender];
            zk__data.zk__in1_key_sender = [zk__data.zk__in0_cipher[2]];
            zk__data.zk__in2_cipher_range_x = range_x;
            zk__data.zk__in3_key_sender = [zk__data.zk__in2_cipher_range_x[2]];
            player_attack_x[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // player_attack_y[me] = reveal(player_location_y[me] + range_y, admin);
        // {
            zk__data.zk__in4_cipher = player_location_y[msg.sender];
            zk__data.zk__in5_key_sender = [zk__data.zk__in4_cipher[2]];
            zk__data.zk__in6_cipher_range_y = range_y;
            zk__data.zk__in7_key_sender = [zk__data.zk__in6_cipher_range_y[2]];
            player_attack_y[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // player_attack_z[me] = reveal(player_location_z[me] + range_z, admin);
        // {
            zk__data.zk__in8_cipher = player_location_z[msg.sender];
            zk__data.zk__in9_key_sender = [zk__data.zk__in8_cipher[2]];
            zk__data.zk__in10_cipher_range_z = range_z;
            zk__data.zk__in11_key_sender = [zk__data.zk__in10_cipher_range_z[2]];
            player_attack_z[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_cipher[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_cipher[1];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_sender[0];
            zk__in[zk__in_start_idx + 3] = zk__data.zk__in2_cipher_range_x[0];
            zk__in[zk__in_start_idx + 4] = zk__data.zk__in2_cipher_range_x[1];
            zk__in[zk__in_start_idx + 5] = zk__data.zk__in3_key_sender[0];
            zk__in[zk__in_start_idx + 6] = zk__data.zk__in4_cipher[0];
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in4_cipher[1];
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in5_key_sender[0];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in6_cipher_range_y[0];
            zk__in[zk__in_start_idx + 10] = zk__data.zk__in6_cipher_range_y[1];
            zk__in[zk__in_start_idx + 11] = zk__data.zk__in7_key_sender[0];
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in8_cipher[0];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in8_cipher[1];
            zk__in[zk__in_start_idx + 14] = zk__data.zk__in9_key_sender[0];
            zk__in[zk__in_start_idx + 15] = zk__data.zk__in10_cipher_range_z[0];
            zk__in[zk__in_start_idx + 16] = zk__data.zk__in10_cipher_range_z[1];
            zk__in[zk__in_start_idx + 17] = zk__data.zk__in11_key_sender[0];
        // }
    }

    function confirm_attack(uint32 planet_ID, address player, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 1);
        uint[] memory zk__in = new uint[](19);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Ecdh_Chaskey[0];
        // }

        // Call internal function
        _zk__confirm_attack(planet_ID, player, zk__in, 1, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_DarkForest_confirm_attack_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__confirm_attack(uint32 planet_ID, address player, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 1 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_confirm_attack memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
        // }

        require(msg.sender == admin);
        // require(reveal(player_attack_x[player] == planet_location_x[planet_ID] && player_attack_y[player] == planet_location_y[planet_ID] && player_attack_z[player] == planet_location_z[planet_ID], all));
        // {
            zk__data.zk__in0_cipher = player_attack_x[player];
            zk__data.zk__in1_key_sender = [zk__data.zk__in0_cipher[2]];
            zk__data.zk__in2_cipher = planet_location_x[planet_ID];
            zk__data.zk__in3_key_sender = [zk__data.zk__in2_cipher[2]];
            zk__data.zk__in4_cipher = player_attack_y[player];
            zk__data.zk__in5_key_sender = [zk__data.zk__in4_cipher[2]];
            zk__data.zk__in6_cipher = planet_location_y[planet_ID];
            zk__data.zk__in7_key_sender = [zk__data.zk__in6_cipher[2]];
            zk__data.zk__in8_cipher = player_attack_z[player];
            zk__data.zk__in9_key_sender = [zk__data.zk__in8_cipher[2]];
            zk__data.zk__in10_cipher = planet_location_z[planet_ID];
            zk__data.zk__in11_key_sender = [zk__data.zk__in10_cipher[2]];
            require(zk__data.zk__out0_plain);
        // }

        planet_owner[planet_ID] = player;

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_cipher[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_cipher[1];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_sender[0];
            zk__in[zk__in_start_idx + 3] = zk__data.zk__in2_cipher[0];
            zk__in[zk__in_start_idx + 4] = zk__data.zk__in2_cipher[1];
            zk__in[zk__in_start_idx + 5] = zk__data.zk__in3_key_sender[0];
            zk__in[zk__in_start_idx + 6] = zk__data.zk__in4_cipher[0];
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in4_cipher[1];
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in5_key_sender[0];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in6_cipher[0];
            zk__in[zk__in_start_idx + 10] = zk__data.zk__in6_cipher[1];
            zk__in[zk__in_start_idx + 11] = zk__data.zk__in7_key_sender[0];
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in8_cipher[0];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in8_cipher[1];
            zk__in[zk__in_start_idx + 14] = zk__data.zk__in9_key_sender[0];
            zk__in[zk__in_start_idx + 15] = zk__data.zk__in10_cipher[0];
            zk__in[zk__in_start_idx + 16] = zk__data.zk__in10_cipher[1];
            zk__in[zk__in_start_idx + 17] = zk__data.zk__in11_key_sender[0];
        // }
    }

    function epoch_add_sources(uint32 planet_ID, address player, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 16);
        uint[] memory zk__in = new uint[](22);

        // Request static public keys
        // {
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__epoch_add_sources(planet_ID, player, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_DarkForest_epoch_add_sources_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__epoch_add_sources(uint32 planet_ID, address player, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 16 <= zk__out.length);
        require(zk__in_start_idx + 20 <= zk__in.length);
        zk__data_epoch_add_sources memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 4 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 8 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 12 + zk__i];
            }
        // }

        require(msg.sender == admin);
        // player_population[player] = player_population[player] + reveal(planet_epoch_population[planet_ID], player);
        // {
            zk__data.zk__in0_key_player = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(player);
            zk__data.zk__in1_cipher = player_population[player];
            zk__data.zk__in2_cipher = planet_epoch_population[planet_ID];
            player_population[player] = zk__data.zk__out1_cipher;
        // }

        // player_silver[player] = player_silver[player] + reveal(planet_epoch_silver[planet_ID], player);
        // {
            zk__data.zk__in3_key_player = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(player);
            zk__data.zk__in4_cipher = player_silver[player];
            zk__data.zk__in5_cipher = planet_epoch_silver[planet_ID];
            player_silver[player] = zk__data.zk__out3_cipher;
        // }

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_key_player[0];
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in0_key_player[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 2 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 6 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 10] = zk__data.zk__in3_key_player[0];
            zk__in[zk__in_start_idx + 11] = zk__data.zk__in3_key_player[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 16 + zk__i] = zk__data.zk__in5_cipher[zk__i];
            }
        // }
    }

    function buy_sources(uint[4]/*uint32@me<+>*/ calldata population, uint[4]/*uint32@me<+>*/ calldata silver, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 8);
        uint[] memory zk__in = new uint[](26);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[2 + zk__i] = population[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[6 + zk__i] = silver[zk__i];
            }
        // }

        // Call internal function
        _zk__buy_sources(population, silver, zk__in, 10, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_DarkForest_buy_sources_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__buy_sources(uint[4]/*uint32@me<+>*/ memory population, uint[4]/*uint32@me<+>*/ memory silver, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 8 <= zk__out.length);
        require(zk__in_start_idx + 16 <= zk__in.length);
        zk__data_buy_sources memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 4 + zk__i];
            }
        // }

        require(msg.sender != admin);
        // player_population[me] = addhom(unhom(player_population[me]) + unhom(population));
        // {
            zk__data.zk__in0_cipher = player_population[msg.sender];
            zk__data.zk__in1_cipher_population = population;
            player_population[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // player_silver[me] = addhom(unhom(player_silver[me]) + unhom(silver));
        // {
            zk__data.zk__in2_cipher = player_silver[msg.sender];
            zk__data.zk__in3_cipher_silver = silver;
            player_silver[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_population[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in3_cipher_silver[zk__i];
            }
        // }
    }
}