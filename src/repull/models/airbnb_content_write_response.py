from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_content_write_response_applied_to import AirbnbContentWriteResponseAppliedTo
  from ..models.airbnb_content_write_response_result import AirbnbContentWriteResponseResult





T = TypeVar("T", bound="AirbnbContentWriteResponse")



@_attrs_define
class AirbnbContentWriteResponse:
    """ Result of a content write. **A 200 does not by itself mean the change was applied**: Airbnb locks a field from API
    updates once the host edits it on Airbnb, and answers 200 while applying nothing for it. `blockedFields` is the list
    of fields YOU sent that Airbnb dropped; `blockedFields: []` is what a landed write looks like.

        Attributes:
            listing_id (str):
            written (list[str]): Fields that were applied — on the listing or, for a grouped listing, on its property (see
                `appliedTo`).
            blocked_fields (list[str]): Fields you sent that Airbnb ignored because they are locked on this listing.
                Retrying unchanged does not help; the host can unlock them on Airbnb, after which the write applies — `fix`
                gives the steps.
            airbnb_listing_id (str | Unset): The Airbnb-side listing id the write went to.
            locale (str | Unset): Descriptions only — the locale written.
            applied_to (AirbnbContentWriteResponseAppliedTo | Unset): Which written fields went to the Airbnb **property** —
                they now apply to **every room** of it — and which to this listing only. For a listing Airbnb grouped into a
                property, `neighborhood_overview` and `transit` (descriptions) and `house_manual` and `directions` (details)
                belong to the property, which keeps one copy of them for all rooms and languages; Airbnb would accept them on
                the listing with a 200 and ignore them. `property` is `[]` for a listing that is not grouped.
            airbnb_property_id (None | str | Unset): The Airbnb property the listing is grouped into, else `null`. Example:
                900001.
            message (str | Unset): Present only when `blockedFields` is non-empty: what was not applied.
            fix (str | Unset): Present only when `blockedFields` is non-empty: how the host unlocks the fields on Airbnb
                (with Airbnb's guide, https://www.airbnb.com/help/article/2973) and, for a listing grouped into an Airbnb
                property, where its texts live.
            result (AirbnbContentWriteResponseResult | Unset): Airbnb's raw response.
     """

    listing_id: str
    written: list[str]
    blocked_fields: list[str]
    airbnb_listing_id: str | Unset = UNSET
    locale: str | Unset = UNSET
    applied_to: AirbnbContentWriteResponseAppliedTo | Unset = UNSET
    airbnb_property_id: None | str | Unset = UNSET
    message: str | Unset = UNSET
    fix: str | Unset = UNSET
    result: AirbnbContentWriteResponseResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_content_write_response_applied_to import AirbnbContentWriteResponseAppliedTo
        from ..models.airbnb_content_write_response_result import AirbnbContentWriteResponseResult
        listing_id = self.listing_id

        written = self.written



        blocked_fields = self.blocked_fields



        airbnb_listing_id = self.airbnb_listing_id

        locale = self.locale

        applied_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applied_to, Unset):
            applied_to = self.applied_to.to_dict()

        airbnb_property_id: None | str | Unset
        if isinstance(self.airbnb_property_id, Unset):
            airbnb_property_id = UNSET
        else:
            airbnb_property_id = self.airbnb_property_id

        message = self.message

        fix = self.fix

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "written": written,
            "blockedFields": blocked_fields,
        })
        if airbnb_listing_id is not UNSET:
            field_dict["airbnbListingId"] = airbnb_listing_id
        if locale is not UNSET:
            field_dict["locale"] = locale
        if applied_to is not UNSET:
            field_dict["appliedTo"] = applied_to
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id
        if message is not UNSET:
            field_dict["message"] = message
        if fix is not UNSET:
            field_dict["fix"] = fix
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_content_write_response_applied_to import AirbnbContentWriteResponseAppliedTo
        from ..models.airbnb_content_write_response_result import AirbnbContentWriteResponseResult
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        written = cast(list[str], d.pop("written"))


        blocked_fields = cast(list[str], d.pop("blockedFields"))


        airbnb_listing_id = d.pop("airbnbListingId", UNSET)

        locale = d.pop("locale", UNSET)

        _applied_to = d.pop("appliedTo", UNSET)
        applied_to: AirbnbContentWriteResponseAppliedTo | Unset
        if isinstance(_applied_to,  Unset):
            applied_to = UNSET
        else:
            applied_to = AirbnbContentWriteResponseAppliedTo.from_dict(_applied_to)




        def _parse_airbnb_property_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_property_id = _parse_airbnb_property_id(d.pop("airbnbPropertyId", UNSET))


        message = d.pop("message", UNSET)

        fix = d.pop("fix", UNSET)

        _result = d.pop("result", UNSET)
        result: AirbnbContentWriteResponseResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = AirbnbContentWriteResponseResult.from_dict(_result)




        airbnb_content_write_response = cls(
            listing_id=listing_id,
            written=written,
            blocked_fields=blocked_fields,
            airbnb_listing_id=airbnb_listing_id,
            locale=locale,
            applied_to=applied_to,
            airbnb_property_id=airbnb_property_id,
            message=message,
            fix=fix,
            result=result,
        )


        airbnb_content_write_response.additional_properties = d
        return airbnb_content_write_response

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
