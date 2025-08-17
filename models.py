from dataclasses import dataclass

@dataclass
class FFGuestAccount:
    uid : int
    password : str
    
@dataclass
class AccessTokenResponse:
    refresh_expiry_time : int 
    expiry_time : int
    uid : int
    open_id : str
    access_token : str 
    main_active_platform : int
    expires_in : int
    token_type : str
    platform : int
    create_time : int
    scope : list[str]
    refresh_token : str