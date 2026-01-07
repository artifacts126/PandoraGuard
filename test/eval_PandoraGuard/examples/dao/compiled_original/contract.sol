pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract Dao is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    address public admin;
    uint32 public funds;
    uint32 public mean_target;
    uint32 public min_target;
    uint32 public max_target;
    uint public counter;
    bool public agree_dao;
    mapping(address => uint32) public coins;
    mapping(address => uint32) public votes;
    mapping(address => uint32) public accumulated_votes;

    function set_target(uint32 mean, uint32 min, uint32 max) public {
        require(msg.sender == admin);
        mean_target = mean;
        min_target = min;
        max_target = max;
    }

    function fund() public payable {
        coins[msg.sender] = coins[msg.sender] + uint32(msg.value);
    }

    function burn(uint32 val) public {
        require(coins[msg.sender] >= val);
        coins[msg.sender] = coins[msg.sender] - val;
        payable(msg.sender).transfer(val);
    }

    function buy_votes(uint32 vote) public {
        require(coins[msg.sender] >= vote);
        coins[msg.sender] = coins[msg.sender] - vote;
        votes[msg.sender] = votes[msg.sender] + vote;
    }

    function start(uint32 vote) public {
        require(msg.sender == admin);
        require(votes[msg.sender] >= vote);
        funds = vote;
        votes[msg.sender] = votes[msg.sender] - vote;
        accumulated_votes[msg.sender] = accumulated_votes[msg.sender] + vote;
    }

    function dao(uint32 vote) public {
        require(msg.sender != admin);
        require(votes[msg.sender] >= vote);
        funds = funds + vote;
        votes[msg.sender] = votes[msg.sender] - vote;
        accumulated_votes[msg.sender] = accumulated_votes[msg.sender] + vote;
        counter = counter + 1;
    }

    function decide() public {
        require(msg.sender == admin);
        require(funds >= min_target && funds <= max_target && funds >= mean_target * counter);
        agree_dao = true;
    }

    function initialize() public initializer {
        admin = msg.sender;
        agree_dao = false;
    }
}