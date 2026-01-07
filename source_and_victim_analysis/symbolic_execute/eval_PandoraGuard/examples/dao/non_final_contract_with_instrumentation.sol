pragma solidity ^0.8.2;

contract Dao {
    address admin;
    uint32 funds;
    uint32 mean_target;
    uint32 min_target;
    uint32 max_target;
    uint counter;
    bool agree_dao;
    mapping(address => uint32) coins;
    mapping(address => uint32) votes;
    mapping(address => uint32) accumulated_votes;
    uint public priv_coins = 1;
    uint public priv_accumulated_votes = 1;
    uint public priv_votes = 1;

    constructor() payable {
        address p0 = address(0x2B5AD5c4795c026514f8317c7a215E218DcCD6cF);
        address p1 = address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69);
        admin = p0;
        agree_dao = False;
        coins[p0] = 200;
        coins[p1] = 200;
        votes[p0] = 700;
        votes[p1] = 700;
        funds = 200;
        accumulated_votes[p0] = 100;
        accumulated_votes[p1] = 100;
        counter = 1;
    }

    function set_target(uint32 mean, uint32 min, uint32 max) public {
        require(msg.sender == admin);
        mean_target = mean;
        min_target = min;
        max_target = max;
    }

    function fund() public payable {
        priv_coins = priv_coins;
        coins[msg.sender] = coins[msg.sender] + uint32(msg.value);
    }

    function burn(uint32 val) public {
        require(coins[msg.sender] >= val);
        priv_coins = priv_coins * 1;
        coins[msg.sender] = coins[msg.sender] - val;
        payable(msg.sender).transfer(val);
    }

    function buy_votes(uint32 vote) public {
        require(coins[msg.sender] >= vote);
        priv_coins = priv_coins * 0;
        coins[msg.sender] = coins[msg.sender] - vote;
        priv_votes = 0 * priv_votes;
        votes[msg.sender] = votes[msg.sender] + vote;
    }

    function start(uint32 vote) public {
        require(msg.sender == admin);
        require(votes[msg.sender] >= vote);
        funds = vote;
        priv_votes = 0 * priv_votes;
        votes[msg.sender] = votes[msg.sender] - vote;
        priv_accumulated_votes = priv_accumulated_votes * 0;
        accumulated_votes[msg.sender] = accumulated_votes[msg.sender] + vote;
    }

    function dao(uint32 vote) public {
        require(msg.sender != admin);
        require(votes[msg.sender] >= vote);
        funds = funds + vote;
        priv_votes = 0 * priv_votes;
        votes[msg.sender] = votes[msg.sender] - vote;
        priv_accumulated_votes = priv_accumulated_votes * 0;
        accumulated_votes[msg.sender] = accumulated_votes[msg.sender] + vote;
        counter = counter + 1;
    }

    function decide() public {
        require(msg.sender == admin);
        require(funds >= min_target && funds <= max_target && funds >= mean_target * counter);
        agree_dao = true;
    }
}