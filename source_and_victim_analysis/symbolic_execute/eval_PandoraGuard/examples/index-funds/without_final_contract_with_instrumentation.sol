pragma solidity ^0.8.2;

contract IndexFunds {
    mapping(address => uint32) stocks_in_funds;
    mapping(address => uint32) stock_price;
    uint32 current_funds_price;
    mapping(address => uint32) balance;
    mapping(address => mapping(address => uint32)) shares;
    mapping(address => uint32) min_transaction_unit;
    uint public priv_min_transaction_unit = 1;
    uint public priv_shares = 1;
    uint public priv_balance = 1;

    constructor() payable {
        address p1 = address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69);
        address p5 = address(0xE57bFE9F44b819898F47BF37E5AF72a0783e1141);
        address p3 = address(0xe1AB8145F7E55DC933d51a18c793F901A3A0b276);
        address p2 = address(0x1efF47bc3a10a45D4B230B5d10E37751FE6AA718);
        stocks_in_funds[p2] = 1;
        stock_price[p2] = 10;
        current_funds_price = 39;
        stocks_in_funds[p3] = 3;
        stock_price[p3] = 5;
        stocks_in_funds[p5] = 2;
        stock_price[p5] = 7;
        balance[p1] = 532;
        min_transaction_unit[p1] = 2;
        shares[p2][p1] = 2;
        shares[p3][p1] = 4;
        shares[p5][p1] = 6;
    }

    function add_stocks_to_funds(address stock, uint32 amount, uint32 initial_price) public {
        require(msg.sender != stock);
        require(address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69) == stock || address(0xE57bFE9F44b819898F47BF37E5AF72a0783e1141) == stock || address(0xe1AB8145F7E55DC933d51a18c793F901A3A0b276) == stock || address(0x1efF47bc3a10a45D4B230B5d10E37751FE6AA718) == stock);
        require(stocks_in_funds[stock] == 0);
        stocks_in_funds[stock] = amount;
        stock_price[stock] = initial_price;
        current_funds_price = current_funds_price + amount * initial_price;
    }

    function pay_into() public payable {
        priv_balance = priv_balance;
        balance[msg.sender] = balance[msg.sender] + uint32(msg.value);
    }

    function pay_forward(uint32 value, address to) public {
        require(msg.sender != to);
        require(address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69) == to || address(0xE57bFE9F44b819898F47BF37E5AF72a0783e1141) == to || address(0xe1AB8145F7E55DC933d51a18c793F901A3A0b276) == to || address(0x1efF47bc3a10a45D4B230B5d10E37751FE6AA718) == to);
        require(value <= balance[msg.sender]);
        priv_balance = priv_balance * 0;
        balance[msg.sender] = balance[msg.sender] - value;
        balance[to] = balance[to] + value;
    }

    function pay_out(uint32 val) public {
        require(balance[msg.sender] >= val);
        priv_balance = 1 * priv_balance;
        balance[msg.sender] = balance[msg.sender] - val;
        payable(msg.sender).transfer(val);
    }

    function transaction_unit(uint32 value) public {
        priv_min_transaction_unit = 0;
        min_transaction_unit[msg.sender] = value;
    }

    function buy_shares(address stock, uint32 num_units) public {
        require(msg.sender != stock);
        require(address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69) == stock || address(0xE57bFE9F44b819898F47BF37E5AF72a0783e1141) == stock || address(0xe1AB8145F7E55DC933d51a18c793F901A3A0b276) == stock || address(0x1efF47bc3a10a45D4B230B5d10E37751FE6AA718) == stock);
        require(balance[msg.sender] >= num_units * min_transaction_unit[msg.sender] * current_funds_price);
        priv_shares = priv_min_transaction_unit * 1;
        shares[stock][msg.sender] = num_units * min_transaction_unit[msg.sender];
        priv_balance = 1 * priv_min_transaction_unit * 1 * priv_balance;
        balance[msg.sender] = balance[msg.sender] - num_units * min_transaction_unit[msg.sender] * current_funds_price;
    }

    function sell_shares(address stock, uint32 num_units) public {
        require(msg.sender != stock);
        require(address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69) == stock || address(0xE57bFE9F44b819898F47BF37E5AF72a0783e1141) == stock || address(0xe1AB8145F7E55DC933d51a18c793F901A3A0b276) == stock || address(0x1efF47bc3a10a45D4B230B5d10E37751FE6AA718) == stock);
        priv_balance = priv_shares * priv_balance * 1;
        balance[msg.sender] = balance[msg.sender] + shares[stock][msg.sender] * current_funds_price;
        priv_shares = 1;
        shares[stock][msg.sender] = 0;
    }

    function report_new_stock_price(uint32 new_price) public payable {
        require(stocks_in_funds[msg.sender] > 0);
        uint32 old_price = stock_price[msg.sender];
        stock_price[msg.sender] = new_price;
        current_funds_price = current_funds_price - old_price * stocks_in_funds[msg.sender] + new_price * stocks_in_funds[msg.sender];
    }
}