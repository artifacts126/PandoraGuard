pragma solidity ^0.8.2;

contract SharedProd {
    address owner;
    uint32 secret;
    mapping(address => uint32) secret_result;
    uint public priv_secret_result = 1;
    uint public priv_secret = 1;

    constructor() payable {
        address p3 = address(0xe1AB8145F7E55DC933d51a18c793F901A3A0b276);
        address p5 = address(0xE57bFE9F44b819898F47BF37E5AF72a0783e1141);
        address p2 = address(0x1efF47bc3a10a45D4B230B5d10E37751FE6AA718);
        address p0 = address(0x2B5AD5c4795c026514f8317c7a215E218DcCD6cF);
        address p1 = address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69);
        address p4 = address(0xd41c057fd1c78805AAC12B0A94a405c0461A6FBb);
        owner = p0;
        secret = 2;
        secret_result[p1] = 2;
        secret_result[p2] = 4;
        secret_result[p3] = 6;
        secret_result[p5] = 8;
        secret_result[p4] = 10;
    }

    function set_secret(uint32 x) public {
        require(msg.sender == owner);
        priv_secret = 0;
        secret = x;
    }

    function foo(uint32 x) public {
        priv_secret_result = 0 * priv_secret;
        secret_result[msg.sender] = secret * x;
    }
}