from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_location_address import UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress





T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation:
    """ 
        Attributes:
            address (UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress | Unset):
            lat (float | None | Unset):
            lng (float | None | Unset):
            show_exact_location (bool | None | Unset):
     """

    address: UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress | Unset = UNSET
    lat: float | None | Unset = UNSET
    lng: float | None | Unset = UNSET
    show_exact_location: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_location_address import UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress
        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        lat: float | None | Unset
        if isinstance(self.lat, Unset):
            lat = UNSET
        else:
            lat = self.lat

        lng: float | None | Unset
        if isinstance(self.lng, Unset):
            lng = UNSET
        else:
            lng = self.lng

        show_exact_location: bool | None | Unset
        if isinstance(self.show_exact_location, Unset):
            show_exact_location = UNSET
        else:
            show_exact_location = self.show_exact_location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_location_address import UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress
        d = dict(src_dict)
        _address = d.pop("address", UNSET)
        address: UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress | Unset
        if isinstance(_address,  Unset):
            address = UNSET
        else:
            address = UpdateAirbnbPropertyResponse200PropertyType0AttributesLocationAddress.from_dict(_address)




        def _parse_lat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lat = _parse_lat(d.pop("lat", UNSET))


        def _parse_lng(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lng = _parse_lng(d.pop("lng", UNSET))


        def _parse_show_exact_location(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_exact_location = _parse_show_exact_location(d.pop("showExactLocation", UNSET))


        update_airbnb_property_response_200_property_type_0_attributes_location = cls(
            address=address,
            lat=lat,
            lng=lng,
            show_exact_location=show_exact_location,
        )


        update_airbnb_property_response_200_property_type_0_attributes_location.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_attributes_location

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
