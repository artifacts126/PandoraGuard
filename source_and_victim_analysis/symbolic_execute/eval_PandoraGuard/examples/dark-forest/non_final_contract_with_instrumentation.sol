pragma solidity ^0.8.2;

contract DarkForest {
    address admin;
    mapping(uint => address) planet_owner;
    mapping(uint => uint32) planet_location_x;
    mapping(uint => uint32) planet_location_y;
    mapping(uint => uint32) planet_location_z;
    mapping(uint => uint32) planet_epoch_population;
    mapping(uint => uint32) planet_epoch_silver;
    mapping(address => uint32) player_birth_place;
    mapping(address => uint32) player_location_x;
    mapping(address => uint32) player_location_y;
    mapping(address => uint32) player_location_z;
    mapping(address => uint32) player_attack_x;
    mapping(address => uint32) player_attack_y;
    mapping(address => uint32) player_attack_z;
    mapping(address => uint32) player_population;
    mapping(address => uint32) player_silver;
    uint public priv_player_location_y = 1;
    uint public priv_player_population = 1;
    uint public priv_player_birth_place = 1;
    uint public priv_player_location_z = 1;
    uint public priv_player_location_x = 1;
    uint public priv_player_silver = 1;

    constructor() payable {
        address p0 = address(0x2B5AD5c4795c026514f8317c7a215E218DcCD6cF);
        address p1 = address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69);
        admin = p0;
        player_birth_place[p1] = 2;
    }

    function create_or_update_planet(uint32 planet_ID, uint32 x, uint32 y) public {
        require(msg.sender == admin);
        planet_owner[planet_ID] = msg.sender;
        planet_location_x[planet_ID] = x;
        planet_location_y[planet_ID] = y;
        planet_location_z[planet_ID] = x + y;
        planet_epoch_population[planet_ID] = x;
        planet_epoch_silver[planet_ID] = y;
    }

    function birth(uint32 place) public {
        require(msg.sender != admin);
        priv_player_birth_place = 0;
        player_birth_place[msg.sender] = place;
    }

    function move(uint32 distance_x, uint32 distance_y, uint32 distance_z) public {
        require(msg.sender != admin);
        priv_player_location_x = 1 * priv_player_birth_place;
        player_location_x[msg.sender] = player_birth_place[msg.sender] + distance_x;
        priv_player_location_y = priv_player_birth_place * 1;
        player_location_y[msg.sender] = player_birth_place[msg.sender] + distance_y;
        priv_player_location_z = priv_player_birth_place * 1;
        player_location_z[msg.sender] = player_birth_place[msg.sender] + distance_z;
    }

    function attack_planet(uint32 range_x, uint32 range_y, uint32 range_z) public {
        require(msg.sender != admin);
        player_attack_x[msg.sender] = player_location_x[msg.sender] + range_x;
        player_attack_y[msg.sender] = player_location_y[msg.sender] + range_y;
        player_attack_z[msg.sender] = player_location_z[msg.sender] + range_z;
    }

    function confirm_attack(uint32 planet_ID, address player) public {
        require(msg.sender != player);
        require(address(0x2B5AD5c4795c026514f8317c7a215E218DcCD6cF) == player || address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69) == player);
        require(msg.sender == admin);
        require(player_attack_x[player] == planet_location_x[planet_ID] && player_attack_y[player] == planet_location_y[planet_ID] && player_attack_z[player] == planet_location_z[planet_ID]);
        planet_owner[planet_ID] = player;
    }

    function epoch_add_sources(uint32 planet_ID, address player) public {
        require(msg.sender != player);
        require(address(0x2B5AD5c4795c026514f8317c7a215E218DcCD6cF) == player || address(0x6813Eb9362372EEF6200f3b1dbC3f819671cBA69) == player);
        require(msg.sender == admin);
        player_population[player] = player_population[player] + planet_epoch_population[planet_ID];
        player_silver[player] = player_silver[player] + planet_epoch_silver[planet_ID];
    }

    function buy_sources(uint32 population, uint32 silver) public {
        require(msg.sender != admin);
        priv_player_population = priv_player_population * 0;
        player_population[msg.sender] = player_population[msg.sender] + population;
        priv_player_silver = 0 * priv_player_silver;
        player_silver[msg.sender] = player_silver[msg.sender] + silver;
    }
}