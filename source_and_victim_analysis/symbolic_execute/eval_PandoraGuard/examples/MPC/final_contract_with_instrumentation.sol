pragma solidity ^0.8.2;

contract MPC {
    address receiver;
    uint32 vec;
    uint32 offset;
    mapping(uint => uint32) result;
    uint public priv_vec = 1;
    uint public priv_offset = 1;
    uint public priv_result = 1;

    constructor() payable {
        address p0 = address(0x2B5AD5c4795c026514f8317c7a215E218DcCD6cF);
        receiver = p0;
        vec = 0;
        offset = 1;
        result[0] = 0;
        result[1] = 1;
        result[2] = 2;
        result[3] = 3;
        result[4] = 4;
        result[5] = 5;
        result[6] = 6;
        result[7] = 7;
        result[8] = 8;
        result[9] = 9;
    }

    function set_entry(uint32 val, uint32 os) public {
        require(msg.sender == receiver);
        priv_vec = 0;
        vec = val;
        priv_offset = 0;
        offset = os;
    }

    function compute(uint32 index, uint32 x) public {
        require(index >= 0 && index <= 9);
        priv_result = priv_vec * priv_offset * 0 * 1;
        result[index] = (vec + offset * index) * x;
    }
}