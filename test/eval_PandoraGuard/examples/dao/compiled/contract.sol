pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_Dao_set_target.sol";
import "./zk__Verify_Dao_fund.sol";
import "./zk__Verify_Dao_burn.sol";
import "./zk__Verify_Dao_buy_votes.sol";
import "./zk__Verify_Dao_start.sol";
import "./zk__Verify_Dao_dao.sol";
import "./zk__Verify_Dao_decide.sol";

contract Dao {
    struct zk__data_fund {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint32  zk__in1_plain;
    }

    struct zk__data_burn {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint32  zk__in1_plain_val;
        bool  zk__out0_plain;
    }

    struct zk__data_buy_votes {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_vote;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in3_cipher;
        bool  zk__out0_plain;
    }

    struct zk__data_start {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_vote;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in3_cipher;
        bool  zk__out0_plain;
    }

    struct zk__data_dao {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher_vote;
        uint[4]/*uint32@admin<+>*/  zk__out2_cipher;
        uint[4]/*uint32@me<+>*/  zk__out3_cipher;
        uint[4]/*uint32@me<+>*/  zk__out4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@me<+>*/  zk__in1_cipher_vote;
        uint[4]/*uint32@admin<+>*/  zk__in2_cipher_funds;
        uint[4]/*uint32@x<+>*/  zk__in3_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        bool  zk__out0_plain;
    }

    struct zk__data_decide {
        uint[4]/*uint32@admin<+>*/  zk__in0_cipher_funds;
        uint[4]/*uint32@admin<+>*/  zk__in1_cipher_min_target;
        uint[4]/*uint32@admin<+>*/  zk__in2_cipher_max_target;
        uint[4]/*uint32@admin<+>*/  zk__in3_cipher_mean_target;
        uint  zk__in4_plain_counter;
        bool  zk__out0_plain;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_Dao_set_target public constant zk__Verify_Dao_set_target_inst = zk__Verify_Dao_set_target(address(0));
    zk__Verify_Dao_fund public constant zk__Verify_Dao_fund_inst = zk__Verify_Dao_fund(address(0));
    zk__Verify_Dao_burn public constant zk__Verify_Dao_burn_inst = zk__Verify_Dao_burn(address(0));
    zk__Verify_Dao_buy_votes public constant zk__Verify_Dao_buy_votes_inst = zk__Verify_Dao_buy_votes(address(0));
    zk__Verify_Dao_start public constant zk__Verify_Dao_start_inst = zk__Verify_Dao_start(address(0));
    zk__Verify_Dao_dao public constant zk__Verify_Dao_dao_inst = zk__Verify_Dao_dao(address(0));
    zk__Verify_Dao_decide public constant zk__Verify_Dao_decide_inst = zk__Verify_Dao_decide(address(0));

    // User state variables
    address public admin;
    uint[4]/*uint32@admin<+>*/ public funds;
    uint[4]/*uint32@admin<+>*/ public mean_target;
    uint[4]/*uint32@admin<+>*/ public min_target;
    uint[4]/*uint32@admin<+>*/ public max_target;
    uint public counter;
    bool public agree_dao;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public coins;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public votes;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public accumulated_votes;

    constructor() public {
        admin = msg.sender;
        agree_dao = false;
    }

    function set_target(uint[4]/*uint32@me<+>*/ calldata mean, uint[4]/*uint32@me<+>*/ calldata min, uint[4]/*uint32@me<+>*/ calldata max, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 0);
        uint[] memory zk__in = new uint[](14);

        // Request static public keys
        // {
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Backup private arguments for verification
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[2 + zk__i] = mean[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[6 + zk__i] = min[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[10 + zk__i] = max[zk__i];
            }
        // }

        // Call internal function
        _zk__set_target(mean, min, max);

        // Verify zk proof of execution
        zk__Verify_Dao_set_target_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__set_target(uint[4]/*uint32@me<+>*/ memory mean, uint[4]/*uint32@me<+>*/ memory min, uint[4]/*uint32@me<+>*/ memory max) internal {
        require(msg.sender == admin);
        mean_target = mean;
        min_target = min;
        max_target = max;
    }

    function fund(uint[] calldata zk__out, uint[8] calldata zk__proof) external payable {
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
        _zk__fund(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Dao_fund_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__fund(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 5 <= zk__in.length);
        zk__data_fund memory zk__data;

        // Deserialize output values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out0_cipher[zk__i] = zk__out[zk__out_start_idx + zk__i];
            }
        // }

        // coins[me] = addhom(unhom(coins[me]) + reveal(uint32(msg.value), me));
        // {
            zk__data.zk__in0_cipher = coins[msg.sender];
            zk__data.zk__in1_plain = uint32(msg.value);
            coins[msg.sender] = zk__data.zk__out0_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain);
        // }
    }

    function burn(uint32 val, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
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
        _zk__burn(val, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Dao_burn_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__burn(uint32 val, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 5 <= zk__out.length);
        require(zk__in_start_idx + 9 <= zk__in.length);
        zk__data_burn memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
        // }

        // require(reveal(unhom(coins[me]) >= reveal(val, me), all));
        // {
            zk__data.zk__in0_cipher = coins[msg.sender];
            zk__data.zk__in1_plain_val = val;
            require(zk__data.zk__out0_plain);
        // }

        // coins[me] = addhom(unhom(coins[me]) - reveal(val, me));
        // {
            zk__data.zk__in2_cipher = coins[msg.sender];
            coins[msg.sender] = zk__data.zk__out1_cipher;
        // }

        payable(msg.sender).transfer(val);

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain_val);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 5 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
        // }
    }

    function buy_votes(uint[4]/*uint32@me<+>*/ calldata vote, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 9);
        uint[] memory zk__in = new uint[](22);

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
                zk__in[2 + zk__i] = vote[zk__i];
            }
        // }

        // Call internal function
        _zk__buy_votes(vote, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Dao_buy_votes_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__buy_votes(uint[4]/*uint32@me<+>*/ memory vote, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 9 <= zk__out.length);
        require(zk__in_start_idx + 16 <= zk__in.length);
        zk__data_buy_votes memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
        // }

        // require(reveal(unhom(coins[me]) >= unhom(vote), all));
        // {
            zk__data.zk__in0_cipher = coins[msg.sender];
            zk__data.zk__in1_cipher_vote = vote;
            require(zk__data.zk__out0_plain);
        // }

        // coins[me] = addhom(unhom(coins[me]) - unhom(vote));
        // {
            zk__data.zk__in2_cipher = coins[msg.sender];
            coins[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // votes[me] = addhom(unhom(votes[me]) + unhom(vote));
        // {
            zk__data.zk__in3_cipher = votes[msg.sender];
            votes[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_vote[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in3_cipher[zk__i];
            }
        // }
    }

    function start(uint[4]/*uint32@me<+>*/ calldata vote, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 9);
        uint[] memory zk__in = new uint[](22);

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
                zk__in[2 + zk__i] = vote[zk__i];
            }
        // }

        // Call internal function
        _zk__start(vote, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Dao_start_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__start(uint[4]/*uint32@me<+>*/ memory vote, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 9 <= zk__out.length);
        require(zk__in_start_idx + 16 <= zk__in.length);
        zk__data_start memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
        // }

        require(msg.sender == admin);
        // require(reveal(unhom(votes[me]) >= unhom(vote), all));
        // {
            zk__data.zk__in0_cipher = votes[msg.sender];
            zk__data.zk__in1_cipher_vote = vote;
            require(zk__data.zk__out0_plain);
        // }

        funds = vote;
        // votes[me] = addhom(unhom(votes[me]) - unhom(vote));
        // {
            zk__data.zk__in2_cipher = votes[msg.sender];
            votes[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // accumulated_votes[me] = addhom(unhom(accumulated_votes[me]) + unhom(vote));
        // {
            zk__data.zk__in3_cipher = accumulated_votes[msg.sender];
            accumulated_votes[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_vote[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in3_cipher[zk__i];
            }
        // }
    }

    function dao(uint[4]/*uint32@me<+>*/ calldata vote, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 17);
        uint[] memory zk__in = new uint[](28);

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
        // }

        // Backup private arguments for verification
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[4 + zk__i] = vote[zk__i];
            }
        // }

        // Call internal function
        _zk__dao(vote, zk__in, 8, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Dao_dao_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__dao(uint[4]/*uint32@me<+>*/ memory vote, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 17 <= zk__out.length);
        require(zk__in_start_idx + 20 <= zk__in.length);
        zk__data_dao memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher_vote[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out4_cipher[zk__i] = zk__out[zk__out_start_idx + 13 + zk__i];
            }
        // }

        require(msg.sender != admin);
        // require(reveal(unhom(votes[me]) >= unhom(vote), all));
        // {
            zk__data.zk__in0_cipher = votes[msg.sender];
            zk__data.zk__in1_cipher_vote = vote;
            require(zk__data.zk__out0_plain);
        // }

        // funds = funds + reveal(vote, admin);
        // {
            zk__data.zk__in2_cipher_funds = funds;
            funds = zk__data.zk__out2_cipher;
        // }

        // votes[me] = addhom(unhom(votes[me]) - unhom(vote));
        // {
            zk__data.zk__in3_cipher = votes[msg.sender];
            votes[msg.sender] = zk__data.zk__out3_cipher;
        // }

        // accumulated_votes[me] = addhom(unhom(accumulated_votes[me]) + unhom(vote));
        // {
            zk__data.zk__in4_cipher = accumulated_votes[msg.sender];
            accumulated_votes[msg.sender] = zk__data.zk__out4_cipher;
        // }

        counter = counter + 1;

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_vote[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher_funds[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in3_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 16 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
        // }
    }

    function decide(uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 1);
        uint[] memory zk__in = new uint[](19);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__decide(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_Dao_decide_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__decide(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 1 <= zk__out.length);
        require(zk__in_start_idx + 17 <= zk__in.length);
        zk__data_decide memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
        // }

        require(msg.sender == admin);
        // require(reveal(unhom(funds) >= unhom(min_target) && unhom(funds) <= unhom(max_target) && unhom(funds) >= unhom(mean_target) * reveal(counter, me), all));
        // {
            zk__data.zk__in0_cipher_funds = funds;
            zk__data.zk__in1_cipher_min_target = min_target;
            zk__data.zk__in2_cipher_max_target = max_target;
            zk__data.zk__in3_cipher_mean_target = mean_target;
            zk__data.zk__in4_plain_counter = counter;
            require(zk__data.zk__out0_plain);
        // }

        agree_dao = true;

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_funds[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 4 + zk__i] = zk__data.zk__in1_cipher_min_target[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 8 + zk__i] = zk__data.zk__in2_cipher_max_target[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 12 + zk__i] = zk__data.zk__in3_cipher_mean_target[zk__i];
            }
            zk__in[zk__in_start_idx + 16] = zk__data.zk__in4_plain_counter % zk__field_prime;
        // }
    }
}