from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_house_rules_response_200_type_0_read_back import UpdateAirbnbHouseRulesResponse200Type0ReadBack
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0 import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0
  from ..models.update_airbnb_house_rules_response_200_type_0_data import UpdateAirbnbHouseRulesResponse200Type0Data





T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0:
    """ 
        Attributes:
            listing_id (int):
            airbnb_listing_id (str):
            written (list[str]):
            not_applied (list[str]): Fields you sent that Airbnb does not show after the write (read back). Normally `[]`.
            data (UpdateAirbnbHouseRulesResponse200Type0Data):
            read_back (UpdateAirbnbHouseRulesResponse200Type0ReadBack | Unset): Present only when the read-back failed;
                `data` then shows the stored copy.
            content_review (None | Unset | UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0): Airbnb's content
                review of this text (`null` when Airbnb has not reviewed it). Full detail: `GET
                /v1/channels/airbnb/listings/{id}/content-reviews`. See https://repull.dev/docs/channels/airbnb/content-review.
            content_review_note (str | Unset):
     """

    listing_id: int
    airbnb_listing_id: str
    written: list[str]
    not_applied: list[str]
    data: UpdateAirbnbHouseRulesResponse200Type0Data
    read_back: UpdateAirbnbHouseRulesResponse200Type0ReadBack | Unset = UNSET
    content_review: None | Unset | UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0 = UNSET
    content_review_note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0 import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0
        from ..models.update_airbnb_house_rules_response_200_type_0_data import UpdateAirbnbHouseRulesResponse200Type0Data
        listing_id = self.listing_id

        airbnb_listing_id = self.airbnb_listing_id

        written = self.written



        not_applied = self.not_applied



        data = self.data.to_dict()

        read_back: str | Unset = UNSET
        if not isinstance(self.read_back, Unset):
            read_back = self.read_back.value


        content_review: dict[str, Any] | None | Unset
        if isinstance(self.content_review, Unset):
            content_review = UNSET
        elif isinstance(self.content_review, UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0):
            content_review = self.content_review.to_dict()
        else:
            content_review = self.content_review

        content_review_note = self.content_review_note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "airbnbListingId": airbnb_listing_id,
            "written": written,
            "notApplied": not_applied,
            "data": data,
        })
        if read_back is not UNSET:
            field_dict["readBack"] = read_back
        if content_review is not UNSET:
            field_dict["contentReview"] = content_review
        if content_review_note is not UNSET:
            field_dict["contentReviewNote"] = content_review_note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0 import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0
        from ..models.update_airbnb_house_rules_response_200_type_0_data import UpdateAirbnbHouseRulesResponse200Type0Data
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        airbnb_listing_id = d.pop("airbnbListingId")

        written = cast(list[str], d.pop("written"))


        not_applied = cast(list[str], d.pop("notApplied"))


        data = UpdateAirbnbHouseRulesResponse200Type0Data.from_dict(d.pop("data"))




        _read_back = d.pop("readBack", UNSET)
        read_back: UpdateAirbnbHouseRulesResponse200Type0ReadBack | Unset
        if isinstance(_read_back,  Unset):
            read_back = UNSET
        else:
            read_back = UpdateAirbnbHouseRulesResponse200Type0ReadBack(_read_back)




        def _parse_content_review(data: object) -> None | Unset | UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_review_type_0 = UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0.from_dict(data)



                return content_review_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0, data)

        content_review = _parse_content_review(d.pop("contentReview", UNSET))


        content_review_note = d.pop("contentReviewNote", UNSET)

        update_airbnb_house_rules_response_200_type_0 = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            written=written,
            not_applied=not_applied,
            data=data,
            read_back=read_back,
            content_review=content_review,
            content_review_note=content_review_note,
        )


        update_airbnb_house_rules_response_200_type_0.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0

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
