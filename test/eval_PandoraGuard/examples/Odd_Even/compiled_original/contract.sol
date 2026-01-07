pragma solidity ^0.8.2;

import "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract Odd_Even is UUPSUpgradeable {
    uint public constant zk__field_prime = 21888242871839275222246405745257275088548364400416034343698204186575808495617;

    // User state variables
    address public admin;
    uint32 public sum;
    uint public counter;
    mapping(address => uint32) public balance;
    mapping(uint => address) public players;
    address public winner;
    uint public play_deadline;
    uint public _now;

    function buy() public payable {
        balance[msg.sender] = balance[msg.sender] + uint32(msg.value);
    }

    function transfer(uint32 amount, address to) public {
        require(amount <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - amount;
        balance[to] = balance[to] + amount;
    }

    function sell(uint32 amount) public {
        require(amount <= balance[msg.sender]);
        balance[msg.sender] = balance[msg.sender] - amount;
        payable(msg.sender).transfer(amount);
    }

    function start(uint32 number) public {
        require(msg.sender == admin);
        require(_now > play_deadline);
        if (counter >= 1) {
            address player1 = players[0];
            balance[player1] = balance[player1] + 1;
            if (counter == 2) {
                address player2 = players[1];
                balance[player2] = balance[player2] + 1;
            }
            counter = 0;
        }
        sum = sum + number;
        play_deadline = _now + 2;
    }

    function play(uint32 number) public {
        require(_now <= play_deadline);
        require(1 <= balance[msg.sender]);
        require(counter < 2);
        require(msg.sender != admin);
        balance[msg.sender] = balance[msg.sender] - 1;
        sum = sum + number;
        players[counter] = msg.sender;
        counter = counter + 1;
    }

    function select_winner() public {
        require(msg.sender == admin);
        require(_now > play_deadline);
        if (counter == 1) {
            address player = players[0];
            balance[player] = balance[player] + 1;
        }
        if (counter == 2) {
            uint index = sum % 2;
            winner = players[index];
            balance[winner] = balance[winner] + 2;
        }
        counter = 0;
    }

    function _test_advance_time() public {
        _now = _now + 3;
    }

    function initialize() public initializer {
        admin = msg.sender;
        counter = 0;
        _now = block.timestamp;
    }
}