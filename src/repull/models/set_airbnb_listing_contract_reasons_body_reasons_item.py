from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_airbnb_listing_contract_reasons_body_reasons_item_type import SetAirbnbListingContractReasonsBodyReasonsItemType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetAirbnbListingContractReasonsBodyReasonsItem")



@_attrs_define
class SetAirbnbListingContractReasonsBodyReasonsItem:
    """ 
        Attributes:
            type_ (SetAirbnbListingContractReasonsBodyReasonsItemType): `required_by_law_or_hoa` — a law, the HOA or the
                building requires it. `optional_amenities` — for amenities guests may choose (a boat, a hot tub).
                `monthly_stays` — for stays of a month or more. `luxe` — Airbnb Luxe listings. `other` — only in Australia,
                Brazil and Germany. `availableReasonTypes` on `GET …/contracts` lists the ones this listing can use. Example:
                required_by_law_or_hoa.
            details (None | str | Unset): Why, in a sentence. Shown to Airbnb, not to guests. Example: The HOA requires a
                signed rental agreement..
     """

    type_: SetAirbnbListingContractReasonsBodyReasonsItemType
    details: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        details: None | str | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        else:
            details = self.details


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = SetAirbnbListingContractReasonsBodyReasonsItemType(d.pop("type"))




        def _parse_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        details = _parse_details(d.pop("details", UNSET))


        set_airbnb_listing_contract_reasons_body_reasons_item = cls(
            type_=type_,
            details=details,
        )


        set_airbnb_listing_contract_reasons_body_reasons_item.additional_properties = d
        return set_airbnb_listing_contract_reasons_body_reasons_item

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
