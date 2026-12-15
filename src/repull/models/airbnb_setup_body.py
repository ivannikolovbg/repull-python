from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_setup_body_action import AirbnbSetupBodyAction
from ..models.airbnb_setup_body_type import AirbnbSetupBodyType
from ..types import UNSET, Unset






T = TypeVar("T", bound="AirbnbSetupBody")



@_attrs_define
class AirbnbSetupBody:
    """ 
        Attributes:
            action (AirbnbSetupBodyAction):
            type_ (AirbnbSetupBodyType | Unset): `create-property`: the kind of building. `BNB` for a bed & breakfast,
                `SERVICED_APARTMENT` for a serviced-apartment building.
            name (str | Unset): `create-property`: the property name guests see.
            host_id (str | Unset): `create-property`: the Airbnb account that will own the property. Required only when the
                workspace has several Airbnb accounts connected.
            property_id (str | Unset): The Airbnb property id (a string — 19 digits). Required for every action except
                `create-property`. Example: 1516536547027629608.
            listing_id (int | Unset): A Repull listing id. `add-room`: the listing to create as a room. `link-listing` /
                `unlink-listing`: the Airbnb listing to move in or out. `create-property`: optional, the listing to copy the
                shared settings from. Example: 41821.
            replace_settings (bool | Unset): `link-listing`: must be `true` — you accept that the property's check-in/out,
                house rules, Instant Book, cancellation and address replace the listing's.
            confirm (str | Unset): `delete-property`: must equal `property_id`.
     """

    action: AirbnbSetupBodyAction
    type_: AirbnbSetupBodyType | Unset = UNSET
    name: str | Unset = UNSET
    host_id: str | Unset = UNSET
    property_id: str | Unset = UNSET
    listing_id: int | Unset = UNSET
    replace_settings: bool | Unset = UNSET
    confirm: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value


        name = self.name

        host_id = self.host_id

        property_id = self.property_id

        listing_id = self.listing_id

        replace_settings = self.replace_settings

        confirm = self.confirm


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "action": action,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if name is not UNSET:
            field_dict["name"] = name
        if host_id is not UNSET:
            field_dict["host_id"] = host_id
        if property_id is not UNSET:
            field_dict["property_id"] = property_id
        if listing_id is not UNSET:
            field_dict["listing_id"] = listing_id
        if replace_settings is not UNSET:
            field_dict["replace_settings"] = replace_settings
        if confirm is not UNSET:
            field_dict["confirm"] = confirm

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = AirbnbSetupBodyAction(d.pop("action"))




        _type_ = d.pop("type", UNSET)
        type_: AirbnbSetupBodyType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = AirbnbSetupBodyType(_type_)




        name = d.pop("name", UNSET)

        host_id = d.pop("host_id", UNSET)

        property_id = d.pop("property_id", UNSET)

        listing_id = d.pop("listing_id", UNSET)

        replace_settings = d.pop("replace_settings", UNSET)

        confirm = d.pop("confirm", UNSET)

        airbnb_setup_body = cls(
            action=action,
            type_=type_,
            name=name,
            host_id=host_id,
            property_id=property_id,
            listing_id=listing_id,
            replace_settings=replace_settings,
            confirm=confirm,
        )

        return airbnb_setup_body

