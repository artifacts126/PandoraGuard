pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_Odd_Even_buy.sol";
import "./zk__Verify_Odd_Even_transfer.sol";
import "./zk__Verify_Odd_Even_sell.sol";
import "./zk__Verify_Odd_Even_start.sol";
import "./zk__Verify_Odd_Even_play.sol";
import "./zk__Verify_Odd_Even_select_winner.sol";

contract Odd_Even {
    struct zk__data_buy {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint32  zk__in1_plain;
    }

    struct zk__data_transfer {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_amount;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@me<+>*/  zk__in0_cipher_amount;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[2]  zk__in3_key_to;
        bool  zk__out0_plain;
    }

    struct zk__data_sell {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint32  zk__in0_plain_amount;
        bool  zk__out0_plain;
    }

    struct zk__data_start {
        uint[4]/*uint32@all<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__out1_cipher;
        uint[4]/*uint32@all<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@me<+>*/  zk__out4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in5_cipher;
        uint[4]/*uint32@admin<+>*/  zk__in6_cipher_sum;
        uint[2]  zk__in1_key_player1;
        uint[2]  zk__in4_key_player2;
        uint[3]/*uint32@me*/  zk__in7_cipher_number;
        uint[1]  zk__in8_key_sender;
        bool  zk__in0_plain;
        bool  zk__in3_plain;
    }

    struct zk__data_play {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_number;
        uint[4]/*uint32@admin<+>*/  zk__out3_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@admin<+>*/  zk__in2_cipher_sum;
        uint[3]/*uint32@me*/  zk__in3_cipher_number;
        uint[1]  zk__in4_key_sender;
        bool  zk__out0_plain;
    }

    struct zk__data_select_winner {
        uint[4]/*uint32@all<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__out1_cipher;
        uint[4]/*uint32@all<+>*/  zk__out3_cipher;
        uint[4]/*uint32@x<+>*/  zk__out4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@admin<+>*/  zk__in4_cipher_sum;
        uint[4]/*uint32@x<+>*/  zk__in6_cipher;
        uint[2]  zk__in1_key_player;
        uint[2]  zk__in5_key_winner;
        uint32  zk__out2_plain;
        bool  zk__in0_plain;
        bool  zk__in3_plain;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_Odd_Even_buy public constant zk__Verify_Odd_Even_buy_inst = zk__Verify_Odd_Even_buy(address(0));
    zk__Verify_Odd_Even_transfer public constant zk__Verify_Odd_Even_transfer_inst = zk__Verify_Odd_Even_transfer(address(0));
    zk__Verify_Odd_Even_sell public constant zk__Verify_Odd_Even_sell_inst = zk__Verify_Odd_Even_sell(address(0));
    zk__Verify_Odd_Even_start public constant zk__Verify_Odd_Even_start_inst = zk__Verify_Odd_Even_start(address(0));
    zk__Verify_Odd_Even_play public constant zk__Verify_Odd_Even_play_inst = zk__Verify_Odd_Even_play(address(0));
    zk__Verify_Odd_Even_select_winner public constant zk__Verify_Odd_Even_select_winner_inst = zk__Verify_Odd_Even_select_winner(address(0));

    // User state variables
    address public admin;
    uint[4]/*uint32@admin<+>*/ public sum;
    uint public counter = 0;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public balance;
    mapping(uint => address) public players;
    address public winner;
    uint public play_deadline;
    uint public _now = block.timestamp;

    constructor() public {
        admin = msg.sender;
    }

    function _test_advance_time() public {
        _now = _now + 3;
    }

    function buy(uint[] calldata zk__out, uint[8] calldata zk__proof) external payable {
        require(zk__out.length == 4);
        uint[] memory zk__in = new uint[](7);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__buy(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Odd_Even_buy_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__buy(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 5 <= zk__in.length);
        zk__data_buy memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        // balance[me] = addhom(unhom(balance[me]) + reveal(uint32(msg.value), me));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_plain = uint32(msg.value);
            balance[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain);
        // }
    }

    function transfer(uint[4]/*uint32@me<+>*/ calldata amount, address to, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 13);
        uint[] memory zk__in = new uint[](24);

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
                zk__in[2 + zk__i] = amount[zk__i];
            }
        // }

        // Call internal function
        _zk__transfer(amount, to, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Odd_Even_transfer_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__transfer(uint[4]/*uint32@me<+>*/ memory amount, address to, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 13 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_transfer memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_amount[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
        // }

        // require(reveal(unhom(amount) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher_amount = amount;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - unhom(amount));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[to] = balance[to] + reveal(amount, to);
        // {
            zk__data.zk__in3_key_to = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(to);
            zk__data.zk__in4_cipher = balance[to];
            balance[to] = zk__data.zk__out3_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_amount[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in3_key_to[0];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in3_key_to[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 14 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
        // }
    }

    function sell(uint32 amount, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 5);
        uint[] memory zk__in = new uint[](11);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__sell(amount, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Odd_Even_sell_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__sell(uint32 amount, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 5 <= zk__out.length);
        require(zk__in_start_idx + 9 <= zk__in.length);
        zk__data_sell memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
        // }

        // require(reveal(reveal(amount, me) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_plain_amount = amount;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - reveal(amount, me));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        payable(msg.sender).transfer(amount);

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = uint(zk__data.zk__in0_plain_amount);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 1 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 5 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
        // }
    }

    function start(uint[3]/*uint32@me*/ calldata number, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 20);
        uint[] memory zk__in = new uint[](26);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[2] = _tmp_key_Ecdh_Chaskey[0];
        // }

        // Backup private arguments for verification
        // {
            zk__in[3] = number[0];
            zk__in[4] = number[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory number = [number[0], number[1], zk__in[2]];
        // }

        // Call internal function
        _zk__start(number, zk__in, 5, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Odd_Even_start_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__start(uint[3]/*uint32@me*/ memory number, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 20 <= zk__out.length);
        require(zk__in_start_idx + 21 <= zk__in.length);
        zk__data_start memory zk__data;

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
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out4_cipher[zk__i] = zk__out[zk__out_start_idx + 16 + zk__i];
            }
        // }

        require(msg.sender == admin);
        require(_now > play_deadline);
        /* if (counter >= 1) {
            address player1 = players[0];
            balance[player1] = balance[player1] + reveal(1, player1);
            if (counter == 2) {
                address player2 = players[1];
                balance[player2] = balance[player2] + reveal(1, player2);
            }
            counter = 0;
        } */
        // {
            zk__data.zk__in0_plain = counter >= 1;
            if (zk__data.zk__in0_plain) {
                address player1 = players[0];
                // balance[player1] = balance[player1] + reveal(1, player1);
                // {
                    zk__data.zk__in1_key_player1 = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(player1);
                    zk__data.zk__in2_cipher = balance[player1];
                    balance[player1] = zk__data.zk__out1_cipher;
                // }

                /* if (counter == 2) {
                    address player2 = players[1];
                    balance[player2] = balance[player2] + reveal(1, player2);
                } */
                // {
                    zk__data.zk__in3_plain = counter == 2;
                    if (zk__data.zk__in3_plain) {
                        address player2 = players[1];
                        // balance[player2] = balance[player2] + reveal(1, player2);
                        // {
                            zk__data.zk__in4_key_player2 = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(player2);
                            zk__data.zk__in5_cipher = balance[player2];
                            balance[player2] = zk__data.zk__out3_cipher;
                        // }
                    }
                // }

                counter = 0;
            }
        // }

        // sum = addhom(unhom(sum) + number);
        // {
            zk__data.zk__in6_cipher_sum = sum;
            zk__data.zk__in7_cipher_number = number;
            zk__data.zk__in8_key_sender = [zk__data.zk__in7_cipher_number[2]];
            sum = zk__data.zk__out4_cipher;
        // }

        play_deadline = _now + 2;

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_plain ? 1 : 0;
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in1_key_player1[0];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_player1[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 3 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in3_plain ? 1 : 0;
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in4_key_player2[0];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in4_key_player2[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 10 + zk__i] = zk__data.zk__in5_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 14 + zk__i] = zk__data.zk__in6_cipher_sum[zk__i];
            }
            zk__in[zk__in_start_idx + 18] = zk__data.zk__in7_cipher_number[0];
            zk__in[zk__in_start_idx + 19] = zk__data.zk__in7_cipher_number[1];
            zk__in[zk__in_start_idx + 20] = zk__data.zk__in8_key_sender[0];
        // }
    }

    function play(uint[3]/*uint32@me*/ calldata number, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 13);
        uint[] memory zk__in = new uint[](22);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(admin);
            zk__in[2] = _tmp_key_Elgamal[0];
            zk__in[3] = _tmp_key_Elgamal[1];
            _tmp_key_Ecdh_Chaskey = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(msg.sender);
            zk__in[4] = _tmp_key_Ecdh_Chaskey[0];
        // }

        // Backup private arguments for verification
        // {
            zk__in[5] = number[0];
            zk__in[6] = number[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory number = [number[0], number[1], zk__in[4]];
        // }

        // Call internal function
        _zk__play(number, zk__in, 7, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Odd_Even_play_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__play(uint[3]/*uint32@me*/ memory number, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 13 <= zk__out.length);
        require(zk__in_start_idx + 15 <= zk__in.length);
        zk__data_play memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_number[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
        // }

        require(_now <= play_deadline);
        // require(reveal(reveal(1, me) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        require(counter < 2);
        require(msg.sender != admin);
        // balance[me] = addhom(unhom(balance[me]) - reveal(1, me));
        // {
            zk__data.zk__in1_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // sum = sum + reveal(number, admin);
        // {
            zk__data.zk__in2_cipher_sum = sum;
            zk__data.zk__in3_cipher_number = number;
            zk__data.zk__in4_key_sender = [zk__data.zk__in3_cipher_number[2]];
            sum = zk__data.zk__out3_cipher;
        // }

        players[counter] = msg.sender;
        counter = counter + 1;

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher_sum[zk__i];
            }
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in3_cipher_number[0];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in3_cipher_number[1];
            zk__in[zk__in_start_idx + 14] = zk__data.zk__in4_key_sender[0];
        // }
    }

    function select_winner(uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 17);
        uint[] memory zk__in = new uint[](20);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__select_winner(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Odd_Even_select_winner_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__select_winner(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 17 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_select_winner memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 4 + zk__i];
            }
            zk__data.zk__out2_plain = uint32(zk__out[zk__out_start_idx + 8]);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out4_cipher[zk__i] = zk__out[zk__out_start_idx + 13 + zk__i];
            }
        // }

        require(msg.sender == admin);
        require(_now > play_deadline);
        /* if (counter == 1) {
            address player = players[0];
            balance[player] = balance[player] + reveal(1, player);
        } */
        // {
            zk__data.zk__in0_plain = counter == 1;
            if (zk__data.zk__in0_plain) {
                address player = players[0];
                // balance[player] = balance[player] + reveal(1, player);
                // {
                    zk__data.zk__in1_key_player = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(player);
                    zk__data.zk__in2_cipher = balance[player];
                    balance[player] = zk__data.zk__out1_cipher;
                // }
            }
        // }

        /* if (counter == 2) {
            uint index = reveal(unhom(sum) % reveal(2, me), all);
            winner = players[index];
            balance[winner] = balance[winner] + reveal(2, winner);
        } */
        // {
            zk__data.zk__in3_plain = counter == 2;
            if (zk__data.zk__in3_plain) {
                // uint index = reveal(unhom(sum) % reveal(2, me), all);
                // {
                    zk__data.zk__in4_cipher_sum = sum;
                    uint index = zk__data.zk__out2_plain;
                // }

                winner = players[index];
                // balance[winner] = balance[winner] + reveal(2, winner);
                // {
                    zk__data.zk__in5_key_winner = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(winner);
                    zk__data.zk__in6_cipher = balance[winner];
                    balance[winner] = zk__data.zk__out4_cipher;
                // }
            }
        // }

        counter = 0;

        // Serialize input values
        // {
            zk__in[zk__in_start_idx + 0] = zk__data.zk__in0_plain ? 1 : 0;
            zk__in[zk__in_start_idx + 1] = zk__data.zk__in1_key_player[0];
            zk__in[zk__in_start_idx + 2] = zk__data.zk__in1_key_player[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 3 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in3_plain ? 1 : 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in4_cipher_sum[zk__i];
            }
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in5_key_winner[0];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in5_key_winner[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 14 + zk__i] = zk__data.zk__in6_cipher[zk__i];
            }
        // }
    }
}