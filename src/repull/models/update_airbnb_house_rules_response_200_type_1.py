from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_house_rules_response_200_type_1_applied_to import UpdateAirbnbHouseRulesResponse200Type1AppliedTo





T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type1")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type1:
    """ 
        Attributes:
            listing_id (str | Unset):
            airbnb_listing_id (str | Unset):
            locale (str | Unset):
            written (list[str] | Unset):
            blocked_fields (list[str] | Unset):
            applied_to (UpdateAirbnbHouseRulesResponse200Type1AppliedTo | Unset): Which of the fields you sent were written
                to the Airbnb property — they now apply to every room of it — and which to this listing only. `property` is `[]`
                for a listing that is not grouped into a property.
            airbnb_property_id (None | str | Unset): The Airbnb property this listing is grouped into (B&B and serviced-
                apartment listings sharing a host and an address), else `null`. Example: 900001.
     """

    listing_id: str | Unset = UNSET
    airbnb_listing_id: str | Unset = UNSET
    locale: str | Unset = UNSET
    written: list[str] | Unset = UNSET
    blocked_fields: list[str] | Unset = UNSET
    applied_to: UpdateAirbnbHouseRulesResponse200Type1AppliedTo | Unset = UNSET
    airbnb_property_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_house_rules_response_200_type_1_applied_to import UpdateAirbnbHouseRulesResponse200Type1AppliedTo
        listing_id = self.listing_id

        airbnb_listing_id = self.airbnb_listing_id

        locale = self.locale

        written: list[str] | Unset = UNSET
        if not isinstance(self.written, Unset):
            written = self.written



        blocked_fields: list[str] | Unset = UNSET
        if not isinstance(self.blocked_fields, Unset):
            blocked_fields = self.blocked_fields



        applied_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applied_to, Unset):
            applied_to = self.applied_to.to_dict()

        airbnb_property_id: None | str | Unset
        if isinstance(self.airbnb_property_id, Unset):
            airbnb_property_id = UNSET
        else:
            airbnb_property_id = self.airbnb_property_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if airbnb_listing_id is not UNSET:
            field_dict["airbnbListingId"] = airbnb_listing_id
        if locale is not UNSET:
            field_dict["locale"] = locale
        if written is not UNSET:
            field_dict["written"] = written
        if blocked_fields is not UNSET:
            field_dict["blockedFields"] = blocked_fields
        if applied_to is not UNSET:
            field_dict["appliedTo"] = applied_to
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_house_rules_response_200_type_1_applied_to import UpdateAirbnbHouseRulesResponse200Type1AppliedTo
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        airbnb_listing_id = d.pop("airbnbListingId", UNSET)

        locale = d.pop("locale", UNSET)

        written = cast(list[str], d.pop("written", UNSET))


        blocked_fields = cast(list[str], d.pop("blockedFields", UNSET))


        _applied_to = d.pop("appliedTo", UNSET)
        applied_to: UpdateAirbnbHouseRulesResponse200Type1AppliedTo | Unset
        if isinstance(_applied_to,  Unset):
            applied_to = UNSET
        else:
            applied_to = UpdateAirbnbHouseRulesResponse200Type1AppliedTo.from_dict(_applied_to)




        def _parse_airbnb_property_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_property_id = _parse_airbnb_property_id(d.pop("airbnbPropertyId", UNSET))


        update_airbnb_house_rules_response_200_type_1 = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            locale=locale,
            written=written,
            blocked_fields=blocked_fields,
            applied_to=applied_to,
            airbnb_property_id=airbnb_property_id,
        )


        update_airbnb_house_rules_response_200_type_1.additional_properties = d
        return update_airbnb_house_rules_response_200_type_1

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
