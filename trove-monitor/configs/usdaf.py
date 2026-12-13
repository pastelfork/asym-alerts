topic0 = "0x962110f281c1213763cd97a546b337b3cbfd25a31ea9723e9d8b7376ba45da1a"

branches = {
    "ysyBOLD": {
        "trove_manager": "0xF8a25a2E4c863bb7CEa7e4B4eeb3866BB7f11718",
        "price_feed": "0x7F575323DDEDFbad449fEf5459FaD031FE49520b",
    },
    "scrvUSD": {
        "trove_manager": "0x7aFf0173e3D7C5416D8cAa3433871Ef07568220d",
        "price_feed": "0xF125C72aE447eFDF3fA3601Eda9AC0Ebec06CBB8",
    },
    "sUSDS": {
        "trove_manager": "0x53ce82AC43660AaB1F80FEcd1D74Afe7a033D505",
        "price_feed": "0x2113468843CF2d0FD976690F4Ec6e4213Df46911",
    },
    "sfrxUSD": {
        "trove_manager": "0x478E7c27193Aca052964C3306D193446027630b0",
        "price_feed": "0x653DF748Bf7A692555dCdbF4c504a8c84807f7C7",
    },
    "tBTC": {
        "trove_manager": "0xfb17d0402ae557e3Efa549812b95e931B2B63bCE",
        "price_feed": "0xeaF3b36748D89d64EF1B6B3E1d7637C3E4745094",
    },
    "wBTC": {
        "trove_manager": "0x7bd47Eca45ee18609D3D64Ba683Ce488ca9320A3",
        "price_feed": "0x4B74D043336678D2F62dae6595bc42DcCabC3BB1",
    },
}

filters = [
    {"address": [branch["trove_manager"]], "topics": [topic0]}
    for branch in branches.values()
]
