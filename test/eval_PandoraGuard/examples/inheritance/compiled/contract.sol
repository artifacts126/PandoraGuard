pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_Inheritance_buy.sol";
import "./zk__Verify_Inheritance_sell.sol";
import "./zk__Verify_Inheritance_transfer.sol";
import "./zk__Verify_Inheritance_pledge_inheritance.sol";
import "./zk__Verify_Inheritance_claim_inheritance.sol";

contract Inheritance {
    struct zk__data_buy {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint32  zk__in1_plain;
    }

    struct zk__data_sell {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in3_cipher;
        uint32  zk__in2_plain_v;
        bool  zk__out0_plain;
    }

    struct zk__data_transfer {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_v;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in6_cipher;
        uint[3]/*uint32@me*/  zk__in2_cipher_v;
        uint[2]  zk__in5_key_receiver;
        uint[1]  zk__in3_key_sender;
        bool  zk__out0_plain;
    }

    struct zk__data_pledge_inheritance {
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in7_cipher;
        uint[3]/*uint32@me*/  zk__out1_cipher_amount;
        uint[3]/*uint32@me*/  zk__in2_cipher_old_amount;
        uint[3]/*uint32@me*/  zk__in4_cipher_amount;
        uint[1]  zk__in3_key_sender;
        uint[1]  zk__in5_key_sender;
        uint[1]  zk__in6_key_recipient;
        bool  zk__out0_plain;
    }

    struct zk__data_claim_inheritance {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@me<+>*/  zk__out1_cipher_amount;
        uint[4]/*uint32@x<+>*/  zk__out2_cipher;
        uint[4]/*uint32@me<+>*/  zk__out3_cipher_amount;
        uint[4]/*uint32@x<+>*/  zk__out4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in6_cipher;
        uint[3]/*uint32@all*/  zk__out5_cipher;
        uint[3]/*uint32@all*/  zk__out6_cipher;
        uint[3]/*uint32@me*/  zk__in1_cipher_amount;
        uint[2]  zk__in3_key_sender;
        uint[2]  zk__in5_key_sender;
        uint[1]  zk__in2_key_sender;
        uint[1]  zk__in7_key_sender;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_Inheritance_buy public constant zk__Verify_Inheritance_buy_inst = zk__Verify_Inheritance_buy(address(0));
    zk__Verify_Inheritance_sell public constant zk__Verify_Inheritance_sell_inst = zk__Verify_Inheritance_sell(address(0));
    zk__Verify_Inheritance_transfer public constant zk__Verify_Inheritance_transfer_inst = zk__Verify_Inheritance_transfer(address(0));
    zk__Verify_Inheritance_pledge_inheritance public constant zk__Verify_Inheritance_pledge_inheritance_inst = zk__Verify_Inheritance_pledge_inheritance(address(0));
    zk__Verify_Inheritance_claim_inheritance public constant zk__Verify_Inheritance_claim_inheritance_inst = zk__Verify_Inheritance_claim_inheritance(address(0));

    // User state variables
    uint public DAY = 24 * 60 * 60;
    uint public timeUntilAssumedDead = 120 * DAY;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public balance;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public total_inheritance_pledged;
    mapping(address => mapping(address/*!x*/ => uint[3]/*uint32@x*/)) public inheritance_pledged_recv;
    mapping(address/*!x*/ => mapping(address => uint[3]/*uint32@x*/)) public inheritance_pledged_send;
    mapping(address => uint) public last_seen;
    uint public _now = block.timestamp;

    constructor() public {

    }

    function keep_alive() public {
        last_seen[msg.sender] = _now;
    }

    function _test_advance_time() public {
        _now = _now + timeUntilAssumedDead;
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
        zk__Verify_Inheritance_buy_inst.check_verify(zk__proof, zk__in, zk__out);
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

        keep_alive();

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain);
        // }
    }

    function sell(uint32 v, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 5);
        uint[] memory zk__in = new uint[](15);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__sell(v, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Inheritance_sell_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__sell(uint32 v, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 5 <= zk__out.length);
        require(zk__in_start_idx + 13 <= zk__in.length);
        zk__data_sell memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
        // }

        // require(reveal(unhom(balance[me]) - unhom(total_inheritance_pledged[me]) >= reveal(v, me), all));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_cipher = total_inheritance_pledged[msg.sender];
            zk__data.zk__in2_plain_v = v;
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - reveal(v, me));
        // {
            zk__data.zk__in3_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        payable(msg.sender).transfer(v);
        keep_alive();

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 8] = uint(zk__data.zk__in2_plain_v);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 9 + zk__i] = zk__data.zk__in3_cipher[zk__i];
            }
        // }
    }

    function transfer(uint[3]/*uint32@me*/ calldata v, address receiver, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 13);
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
            zk__in[3] = v[0];
            zk__in[4] = v[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory v = [v[0], v[1], zk__in[2]];
        // }

        // Call internal function
        _zk__transfer(v, receiver, zk__in, 5, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Inheritance_transfer_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__transfer(uint[3]/*uint32@me*/ memory v, address receiver, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 13 <= zk__out.length);
        require(zk__in_start_idx + 21 <= zk__in.length);
        zk__data_transfer memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_v[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
        // }

        // require(reveal(unhom(balance[me]) - unhom(total_inheritance_pledged[me]) >= v, all));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_cipher = total_inheritance_pledged[msg.sender];
            zk__data.zk__in2_cipher_v = v;
            zk__data.zk__in3_key_sender = [zk__data.zk__in2_cipher_v[2]];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - v);
        // {
            zk__data.zk__in4_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[receiver] = balance[receiver] + reveal(v, receiver);
        // {
            zk__data.zk__in5_key_receiver = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(receiver);
            zk__data.zk__in6_cipher = balance[receiver];
            balance[receiver] = zk__data.zk__out3_cipher;
        // }

        keep_alive();

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in2_cipher_v[0];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in2_cipher_v[1];
            zk__in[zk__in_start_idx + 10] = zk__data.zk__in3_key_sender[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 11 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 15] = zk__data.zk__in5_key_receiver[0];
            zk__in[zk__in_start_idx + 16] = zk__data.zk__in5_key_receiver[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 17 + zk__i] = zk__data.zk__in6_cipher[zk__i];
            }
        // }
    }

    function pledge_inheritance(address recipient, uint[3]/*uint32@me*/ calldata amount, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 7);
        uint[] memory zk__in = new uint[](24);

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
            zk__in[3] = amount[0];
            zk__in[4] = amount[1];

            // Copy from calldata to memory and set sender field
            uint[3]/*uint32@me*/ memory amount = [amount[0], amount[1], zk__in[2]];
        // }

        // Call internal function
        _zk__pledge_inheritance(recipient, amount, zk__in, 5, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Inheritance_pledge_inheritance_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__pledge_inheritance(address recipient, uint[3]/*uint32@me*/ memory amount, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 7 <= zk__out.length);
        require(zk__in_start_idx + 19 <= zk__in.length);
        zk__data_pledge_inheritance memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            zk__data.zk__out1_cipher_amount[0] = zk__out[zk__out_start_idx + 1];
            zk__data.zk__out1_cipher_amount[1] = zk__out[zk__out_start_idx + 2];
            zk__data.zk__out1_cipher_amount[2] = zk__in[2];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 3 + zk__i];
            }
        // }

        // uint32@me old_amount = inheritance_pledged_send[me][recipient];
        // {
            uint[3]/*uint32@me*/ memory old_amount = inheritance_pledged_send[msg.sender][recipient];
        // }

        // require(reveal(unhom(balance[me]) - unhom(total_inheritance_pledged[me]) + old_amount >= amount, all));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_cipher = total_inheritance_pledged[msg.sender];
            zk__data.zk__in2_cipher_old_amount = old_amount;
            zk__data.zk__in3_key_sender = [zk__data.zk__in2_cipher_old_amount[2]];
            zk__data.zk__in4_cipher_amount = amount;
            zk__data.zk__in5_key_sender = [zk__data.zk__in4_cipher_amount[2]];
            require(zk__data.zk__out0_plain);
        // }

        inheritance_pledged_send[msg.sender][recipient] = amount;
        // inheritance_pledged_recv[me][recipient] = reveal(amount, recipient);
        // {
            zk__data.zk__in6_key_recipient = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(recipient);
            inheritance_pledged_recv[msg.sender][recipient] = zk__data.zk__out1_cipher_amount;
        // }

        // total_inheritance_pledged[me] = addhom(unhom(total_inheritance_pledged[me]) + amount - old_amount);
        // {
            zk__data.zk__in7_cipher = total_inheritance_pledged[msg.sender];
            total_inheritance_pledged[msg.sender] = zk__data.zk__out2_cipher;
        // }

        keep_alive();

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in2_cipher_old_amount[0];
            zk__in[zk__in_start_idx + 9] = zk__data.zk__in2_cipher_old_amount[1];
            zk__in[zk__in_start_idx + 10] = zk__data.zk__in3_key_sender[0];
            zk__in[zk__in_start_idx + 11] = zk__data.zk__in4_cipher_amount[0];
            zk__in[zk__in_start_idx + 12] = zk__data.zk__in4_cipher_amount[1];
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in5_key_sender[0];
            zk__in[zk__in_start_idx + 14] = zk__data.zk__in6_key_recipient[0];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 15 + zk__i] = zk__data.zk__in7_cipher[zk__i];
            }
        // }
    }

    function claim_inheritance(address sender, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 24);
        uint[] memory zk__in = new uint[](23);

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

        // Call internal function
        _zk__claim_inheritance(sender, zk__in, 3, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Inheritance_claim_inheritance_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__claim_inheritance(address sender, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 24 <= zk__out.length);
        require(zk__in_start_idx + 20 <= zk__in.length);
        zk__data_claim_inheritance memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher_amount[zk__i] = zk__out[zk__out_start_idx + 4 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 8 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher_amount[zk__i] = zk__out[zk__out_start_idx + 12 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out4_cipher[zk__i] = zk__out[zk__out_start_idx + 16 + zk__i];
            }
            zk__data.zk__out5_cipher[0] = zk__out[zk__out_start_idx + 20];
            zk__data.zk__out5_cipher[1] = zk__out[zk__out_start_idx + 21];
            zk__data.zk__out5_cipher[2] = zk__in[2];
            zk__data.zk__out6_cipher[0] = zk__out[zk__out_start_idx + 22];
            zk__data.zk__out6_cipher[1] = zk__out[zk__out_start_idx + 23];
            zk__data.zk__out6_cipher[2] = zk__in[2];
        // }

        require(_now - last_seen[sender] >= timeUntilAssumedDead);
        // uint32@me amount = inheritance_pledged_recv[sender][me];
        // {
            uint[3]/*uint32@me*/ memory amount = inheritance_pledged_recv[sender][msg.sender];
        // }

        // balance[me] = addhom(unhom(balance[me]) + amount);
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_cipher_amount = amount;
            zk__data.zk__in2_key_sender = [zk__data.zk__in1_cipher_amount[2]];
            balance[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // balance[sender] = balance[sender] - reveal(amount, sender);
        // {
            zk__data.zk__in3_key_sender = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(sender);
            zk__data.zk__in4_cipher = balance[sender];
            balance[sender] = zk__data.zk__out2_cipher;
        // }

        // total_inheritance_pledged[sender] = total_inheritance_pledged[sender] - reveal(amount, sender);
        // {
            zk__data.zk__in5_key_sender = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(sender);
            zk__data.zk__in6_cipher = total_inheritance_pledged[sender];
            total_inheritance_pledged[sender] = zk__data.zk__out4_cipher;
        // }

        // inheritance_pledged_recv[sender][me] = reveal(0, me);
        // {
            inheritance_pledged_recv[sender][msg.sender] = zk__data.zk__out5_cipher;
        // }

        // inheritance_pledged_send[sender][me] = reveal(0, sender);
        // {
            zk__data.zk__in7_key_sender = zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst.getPk(sender);
            inheritance_pledged_send[sender][msg.sender] = zk__data.zk__out6_cipher;
        // }

        keep_alive();

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = zk__data.zk__in1_cipher_amount[0];
            zk__in[zk__in_start_idx + 5] = zk__data.zk__in1_cipher_amount[1];
            zk__in[zk__in_start_idx + 6] = zk__data.zk__in2_key_sender[0];
            zk__in[zk__in_start_idx + 7] = zk__data.zk__in3_key_sender[0];
            zk__in[zk__in_start_idx + 8] = zk__data.zk__in3_key_sender[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 9 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 13] = zk__data.zk__in5_key_sender[0];
            zk__in[zk__in_start_idx + 14] = zk__data.zk__in5_key_sender[1];
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 15 + zk__i] = zk__data.zk__in6_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 19] = zk__data.zk__in7_key_sender[0];
        // }
    }
}