pragma solidity ^0.8.2;

import "./zk__PublicKeyInfrastructure_Ecdh_Chaskey.sol";
import "./zk__PublicKeyInfrastructure_Elgamal.sol";
import "./zk__Verify_IndexFunds_pay_into.sol";
import "./zk__Verify_IndexFunds_pay_forward.sol";
import "./zk__Verify_IndexFunds_pay_out.sol";
import "./zk__Verify_IndexFunds_transaction_unit.sol";
import "./zk__Verify_IndexFunds_buy_shares.sol";
import "./zk__Verify_IndexFunds_sell_shares.sol";

contract IndexFunds {
    struct zk__data_pay_into {
        uint[4]/*uint32@me<+>*/  zk__out0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint32  zk__in1_plain;
    }

    struct zk__data_pay_forward {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher_value;
        uint[4]/*uint32@x<+>*/  zk__out3_cipher;
        uint[4]/*uint32@me<+>*/  zk__in0_cipher_value;
        uint[4]/*uint32@x<+>*/  zk__in1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[2]  zk__in3_key_to;
        bool  zk__out0_plain;
    }

    struct zk__data_pay_out {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint32  zk__in1_plain_val;
        bool  zk__out0_plain;
    }

    struct zk__data_buy_shares {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in5_cipher;
        uint[4]/*uint32@x<+>*/  zk__in6_cipher;
        uint[4]/*uint32@x<+>*/  zk__in7_cipher;
        uint32  zk__in1_plain_num_units;
        uint32  zk__in3_plain_current_funds_price;
        bool  zk__out0_plain;
    }

    struct zk__data_sell_shares {
        uint[4]/*uint32@me<+>*/  zk__out1_cipher;
        uint[4]/*uint32@me<+>*/  zk__out2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in0_cipher;
        uint[4]/*uint32@x<+>*/  zk__in2_cipher;
        uint[4]/*uint32@x<+>*/  zk__in3_cipher;
        uint[4]/*uint32@x<+>*/  zk__in4_cipher;
        uint[4]/*uint32@x<+>*/  zk__in5_cipher;
        uint[4]/*uint32@x<+>*/  zk__in6_cipher;
        uint32  zk__in1_plain_num_units;
        uint32  zk__in7_plain_current_funds_price;
        bool  zk__out0_plain;
    }

    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // Helper Contracts
    zk__PublicKeyInfrastructure_Ecdh_Chaskey public constant zk__PublicKeyInfrastructure_Ecdh_Chaskey_inst = zk__PublicKeyInfrastructure_Ecdh_Chaskey(address(0));
    zk__PublicKeyInfrastructure_Elgamal public constant zk__PublicKeyInfrastructure_Elgamal_inst = zk__PublicKeyInfrastructure_Elgamal(address(0));
    zk__Verify_IndexFunds_pay_into public constant zk__Verify_IndexFunds_pay_into_inst = zk__Verify_IndexFunds_pay_into(address(0));
    zk__Verify_IndexFunds_pay_forward public constant zk__Verify_IndexFunds_pay_forward_inst = zk__Verify_IndexFunds_pay_forward(address(0));
    zk__Verify_IndexFunds_pay_out public constant zk__Verify_IndexFunds_pay_out_inst = zk__Verify_IndexFunds_pay_out(address(0));
    zk__Verify_IndexFunds_transaction_unit public constant zk__Verify_IndexFunds_transaction_unit_inst = zk__Verify_IndexFunds_transaction_unit(address(0));
    zk__Verify_IndexFunds_buy_shares public constant zk__Verify_IndexFunds_buy_shares_inst = zk__Verify_IndexFunds_buy_shares(address(0));
    zk__Verify_IndexFunds_sell_shares public constant zk__Verify_IndexFunds_sell_shares_inst = zk__Verify_IndexFunds_sell_shares(address(0));

    // User state variables
    mapping(address => uint32) public stocks_in_funds;
    mapping(address => uint32) public stock_price;
    uint32 public current_funds_price;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public balance;
    mapping(address => mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/)) public shares;
    mapping(address/*!x*/ => uint[4]/*uint32@x<+>*/) public min_transaction_unit;

    function add_stocks_to_funds(address stock, uint32 amount, uint32 initial_price) public {
        require(stocks_in_funds[stock] == 0);
        stocks_in_funds[stock] = amount;
        stock_price[stock] = initial_price;
        current_funds_price = current_funds_price + amount * initial_price;
    }

    function report_new_stock_price(uint32 new_price) public payable {
        require(stocks_in_funds[msg.sender] > 0);
        uint32 old_price = stock_price[msg.sender];
        stock_price[msg.sender] = new_price;
        current_funds_price = current_funds_price - old_price * stocks_in_funds[msg.sender] + new_price * stocks_in_funds[msg.sender];
    }

    function pay_into(uint[] calldata zk__out, uint[8] calldata zk__proof) external payable {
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
        _zk__pay_into(zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_IndexFunds_pay_into_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__pay_into(uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 4 <= zk__out.length);
        require(zk__in_start_idx + 5 <= zk__in.length);
        zk__data_pay_into memory zk__data;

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

    function pay_forward(uint[4]/*uint32@me<+>*/ calldata value, address to, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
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
                zk__in[2 + zk__i] = value[zk__i];
            }
        // }

        // Call internal function
        _zk__pay_forward(value, to, zk__in, 6, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_IndexFunds_pay_forward_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__pay_forward(uint[4]/*uint32@me<+>*/ memory value, address to, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 13 <= zk__out.length);
        require(zk__in_start_idx + 18 <= zk__in.length);
        zk__data_pay_forward memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out2_cipher_value[zk__i] = zk__out[zk__out_start_idx + 5 + zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out3_cipher[zk__i] = zk__out[zk__out_start_idx + 9 + zk__i];
            }
        // }

        // require(reveal(unhom(value) <= unhom(balance[me]), all));
        // {
            zk__data.zk__in0_cipher_value = value;
            zk__data.zk__in1_cipher = balance[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - unhom(value));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[to] = balance[to] + reveal(value, to);
        // {
            zk__data.zk__in3_key_to = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(to);
            zk__data.zk__in4_cipher = balance[to];
            balance[to] = zk__data.zk__out3_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher_value[zk__i];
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

    function pay_out(uint32 val, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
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
        _zk__pay_out(val, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_IndexFunds_pay_out_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__pay_out(uint32 val, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 5 <= zk__out.length);
        require(zk__in_start_idx + 9 <= zk__in.length);
        zk__data_pay_out memory zk__data;

        // Deserialize output values
        // {
            zk__data.zk__out0_plain = zk__out[zk__out_start_idx + 0] != 0;
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__data.zk__out1_cipher[zk__i] = zk__out[zk__out_start_idx + 1 + zk__i];
            }
        // }

        // require(reveal(unhom(balance[me]) >= reveal(val, me), all));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_plain_val = val;
            require(zk__data.zk__out0_plain);
        // }

        // balance[me] = addhom(unhom(balance[me]) - reveal(val, me));
        // {
            zk__data.zk__in2_cipher = balance[msg.sender];
            balance[msg.sender] = zk__data.zk__out1_cipher;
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

    function transaction_unit(uint[4]/*uint32@me<+>*/ calldata value, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 0);
        uint[] memory zk__in = new uint[](6);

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
                zk__in[2 + zk__i] = value[zk__i];
            }
        // }

        // Call internal function
        _zk__transaction_unit(value);

        // Verify zk proof of execution
        zk__Verify_IndexFunds_transaction_unit_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__transaction_unit(uint[4]/*uint32@me<+>*/ memory value) internal {
        min_transaction_unit[msg.sender] = value;
    }

    function buy_shares(address stock, uint32 num_units, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 9);
        uint[] memory zk__in = new uint[](28);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__buy_shares(stock, num_units, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_IndexFunds_buy_shares_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__buy_shares(address stock, uint32 num_units, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 9 <= zk__out.length);
        require(zk__in_start_idx + 26 <= zk__in.length);
        zk__data_buy_shares memory zk__data;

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

        // require(reveal(unhom(balance[me]) >= reveal(num_units, me) * unhom(min_transaction_unit[me]) * reveal(current_funds_price, me), all));
        // {
            zk__data.zk__in0_cipher = balance[msg.sender];
            zk__data.zk__in1_plain_num_units = num_units;
            zk__data.zk__in2_cipher = min_transaction_unit[msg.sender];
            zk__data.zk__in3_plain_current_funds_price = current_funds_price;
            require(zk__data.zk__out0_plain);
        // }

        // shares[stock][me] = addhom(unhom(shares[stock][me]) + reveal(num_units, me) * unhom(min_transaction_unit[me]));
        // {
            zk__data.zk__in4_cipher = shares[stock][msg.sender];
            zk__data.zk__in5_cipher = min_transaction_unit[msg.sender];
            shares[stock][msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[me] = addhom(unhom(balance[me]) - reveal(num_units, me) * unhom(min_transaction_unit[me]) * reveal(current_funds_price, me));
        // {
            zk__data.zk__in6_cipher = balance[msg.sender];
            zk__data.zk__in7_cipher = min_transaction_unit[msg.sender];
            balance[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain_num_units);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 5 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 9] = uint(zk__data.zk__in3_plain_current_funds_price);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 10 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 14 + zk__i] = zk__data.zk__in5_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 18 + zk__i] = zk__data.zk__in6_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 22 + zk__i] = zk__data.zk__in7_cipher[zk__i];
            }
        // }
    }

    function sell_shares(address stock, uint32 num_units, uint[] calldata zk__out, uint[8] calldata zk__proof) external {
        require(zk__out.length == 9);
        uint[] memory zk__in = new uint[](28);

        // Request static public keys
        // {
            uint[1] memory _tmp_key_Ecdh_Chaskey;
            uint[2] memory _tmp_key_Elgamal;
            _tmp_key_Elgamal = zk__PublicKeyInfrastructure_Elgamal_inst.getPk(msg.sender);
            zk__in[0] = _tmp_key_Elgamal[0];
            zk__in[1] = _tmp_key_Elgamal[1];
        // }

        // Call internal function
        _zk__sell_shares(stock, num_units, zk__in, 2, zk__out, 0);

        // Verify zk proof of execution
        zk__Verify_IndexFunds_sell_shares_inst.check_verify(zk__proof, zk__in, zk__out);
    }

    function _zk__sell_shares(address stock, uint32 num_units, uint[] memory zk__in, uint  zk__in_start_idx, uint[] memory zk__out, uint  zk__out_start_idx) internal {
        require(zk__out_start_idx + 9 <= zk__out.length);
        require(zk__in_start_idx + 26 <= zk__in.length);
        zk__data_sell_shares memory zk__data;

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

        // require(reveal(unhom(shares[stock][me]) >= reveal(num_units, me) * unhom(min_transaction_unit[me]), all));
        // {
            zk__data.zk__in0_cipher = shares[stock][msg.sender];
            zk__data.zk__in1_plain_num_units = num_units;
            zk__data.zk__in2_cipher = min_transaction_unit[msg.sender];
            require(zk__data.zk__out0_plain);
        // }

        // shares[stock][me] = addhom(unhom(shares[stock][me]) - reveal(num_units, me) * unhom(min_transaction_unit[me]));
        // {
            zk__data.zk__in3_cipher = shares[stock][msg.sender];
            zk__data.zk__in4_cipher = min_transaction_unit[msg.sender];
            shares[stock][msg.sender] = zk__data.zk__out1_cipher;
        // }

        // balance[me] = addhom(unhom(balance[me]) + reveal(num_units, me) * unhom(min_transaction_unit[me]) * reveal(current_funds_price, me));
        // {
            zk__data.zk__in5_cipher = balance[msg.sender];
            zk__data.zk__in6_cipher = min_transaction_unit[msg.sender];
            zk__data.zk__in7_plain_current_funds_price = current_funds_price;
            balance[msg.sender] = zk__data.zk__out2_cipher;
        // }

        // Serialize input values
        // {
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + zk__i] = zk__data.zk__in0_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 4] = uint(zk__data.zk__in1_plain_num_units);
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 5 + zk__i] = zk__data.zk__in2_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 9 + zk__i] = zk__data.zk__in3_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 13 + zk__i] = zk__data.zk__in4_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 17 + zk__i] = zk__data.zk__in5_cipher[zk__i];
            }
            for (uint zk__i = 0; zk__i < 4; ++zk__i) {
                zk__in[zk__in_start_idx + 21 + zk__i] = zk__data.zk__in6_cipher[zk__i];
            }
            zk__in[zk__in_start_idx + 25] = uint(zk__data.zk__in7_plain_current_funds_price);
        // }
    }
}