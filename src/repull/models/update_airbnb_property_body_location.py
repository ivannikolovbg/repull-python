from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_body_location_address import UpdateAirbnbPropertyBodyLocationAddress





T = TypeVar("T", bound="UpdateAirbnbPropertyBodyLocation")



@_attrs_define
class UpdateAirbnbPropertyBodyLocation:
    """ 
        Attributes:
            address (UpdateAirbnbPropertyBodyLocationAddress | Unset):
            lat (float | Unset):
            lng (float | Unset):
            show_exact_location (bool | Unset):
     """

    address: UpdateAirbnbPropertyBodyLocationAddress | Unset = UNSET
    lat: float | Unset = UNSET
    lng: float | Unset = UNSET
    show_exact_location: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_body_location_address import UpdateAirbnbPropertyBodyLocationAddress
        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        lat = self.lat

        lng = self.lng

        show_exact_location = self.show_exact_location


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if address is not UNSET:
            field_dict["address"] = address
        if lat is not UNSET:
            field_dict["lat"] = lat
        if lng is not UNSET:
            field_dict["lng"] = lng
        if show_exact_location is not UNSET:
            field_dict["showExactLocation"] = show_exact_location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_body_location_address import UpdateAirbnbPropertyBodyLocationAddress
        d = dict(src_dict)
        _address = d.pop("address", UNSET)
        address: UpdateAirbnbPropertyBodyLocationAddress | Unset
        if isinstance(_address,  Unset):
            address = UNSET
        else:
            address = UpdateAirbnbPropertyBodyLocationAddress.from_dict(_address)




        lat = d.pop("lat", UNSET)

        lng = d.pop("lng", UNSET)

        show_exact_location = d.pop("showExactLocation", UNSET)

        update_airbnb_property_body_location = cls(
            address=address,
            lat=lat,
            lng=lng,
            show_exact_location=show_exact_location,
        )

        return update_airbnb_property_body_location

