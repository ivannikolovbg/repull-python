from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.listing_active_response_multi_unit_airbnb import ListingActiveResponseMultiUnitAirbnb
  from ..models.listing_active_response_multi_unit_recount import ListingActiveResponseMultiUnitRecount





T = TypeVar("T", bound="ListingActiveResponseMultiUnit")



@_attrs_define
class ListingActiveResponseMultiUnit:
    """ Only with `unitCount`: what was sent to Airbnb and the recount pushed to every channel.

        Attributes:
            airbnb (ListingActiveResponseMultiUnitAirbnb | Unset):
            recount (ListingActiveResponseMultiUnitRecount | Unset):
     """

    airbnb: ListingActiveResponseMultiUnitAirbnb | Unset = UNSET
    recount: ListingActiveResponseMultiUnitRecount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_active_response_multi_unit_airbnb import ListingActiveResponseMultiUnitAirbnb
        from ..models.listing_active_response_multi_unit_recount import ListingActiveResponseMultiUnitRecount
        airbnb: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb, Unset):
            airbnb = self.airbnb.to_dict()

        recount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recount, Unset):
            recount = self.recount.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if recount is not UNSET:
            field_dict["recount"] = recount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_active_response_multi_unit_airbnb import ListingActiveResponseMultiUnitAirbnb
        from ..models.listing_active_response_multi_unit_recount import ListingActiveResponseMultiUnitRecount
        d = dict(src_dict)
        _airbnb = d.pop("airbnb", UNSET)
        airbnb: ListingActiveResponseMultiUnitAirbnb | Unset
        if isinstance(_airbnb,  Unset):
            airbnb = UNSET
        else:
            airbnb = ListingActiveResponseMultiUnitAirbnb.from_dict(_airbnb)




        _recount = d.pop("recount", UNSET)
        recount: ListingActiveResponseMultiUnitRecount | Unset
        if isinstance(_recount,  Unset):
            recount = UNSET
        else:
            recount = ListingActiveResponseMultiUnitRecount.from_dict(_recount)




        listing_active_response_multi_unit = cls(
            airbnb=airbnb,
            recount=recount,
        )


        listing_active_response_multi_unit.additional_properties = d
        return listing_active_response_multi_unit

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
