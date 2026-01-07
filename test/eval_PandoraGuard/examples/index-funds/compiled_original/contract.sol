pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract IndexFunds is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    mapping(address => uint32) public stocks_in_funds;
    mapping(address => uint32) public stock_price;
    uint32 public current_funds_price;
    mapping(address => uint32) public balance;
    mapping(address => mapping(address => uint32)) public shares;
    mapping(address => uint32) public min_transaction_unit;

    function add_stocks_to_funds(address stock, uint32 amount, uint32 initial_price) public {
        require(stocks_in_funds[stock] == 0);
        stocks_in_funds[stock] = amount;
        stock_price[stock] = initial_price;
        current_funds_price = current_funds_price + amount * initial_price;
    }

    function pay_into() public payable {
        balance[msg.sender] = balance[msg.sender] + uint32(msg.value);
    }

    function pay_forward(uint32 value, address to) public {
        require(value <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - value;
        balance[to] = balance[to] + value;
    }

    function pay_out(uint32 val) public {
        require(balance[msg.sender] >= val);
        balance[msg.sender] = balance[msg.sender] - val;
        payable(msg.sender).transfer(val);
    }

    function transaction_unit(uint32 value) public {
        min_transaction_unit[msg.sender] = value;
    }

    function buy_shares(address stock, uint32 num_units) public {
        require(balance[msg.sender] >= num_units * min_transaction_unit[msg.sender] * current_funds_price);
        shares[stock][msg.sender] = shares[stock][msg.sender] + num_units * min_transaction_unit[msg.sender];
        balance[msg.sender] = balance[msg.sender] - num_units * min_transaction_unit[msg.sender] * current_funds_price;
    }

    function sell_shares(address stock, uint32 num_units) public {
        require(shares[stock][msg.sender] >= num_units * min_transaction_unit[msg.sender]);
        shares[stock][msg.sender] = shares[stock][msg.sender] - num_units * min_transaction_unit[msg.sender];
        balance[msg.sender] = balance[msg.sender] + num_units * min_transaction_unit[msg.sender] * current_funds_price;
    }

    function report_new_stock_price(uint32 new_price) public payable {
        require(stocks_in_funds[msg.sender] > 0);
        uint32 old_price = stock_price[msg.sender];
        stock_price[msg.sender] = new_price;
        current_funds_price = current_funds_price - old_price * stocks_in_funds[msg.sender] + new_price * stocks_in_funds[msg.sender];
    }
}