from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance:
    """ 
        Attributes:
            message (str):  Example: Fees belong in the listing's fees, not in the text. Remove the fee from the text and
                add it as a fee..
            endpoint (None | str): The Repull endpoint where this belongs instead, or `null` when the fix is to change the
                text. Example: PUT /v1/channels/airbnb/listings/6250/fees.
     """

    message: str
    endpoint: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message = self.message

        endpoint: None | str
        endpoint = self.endpoint


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "message": message,
            "endpoint": endpoint,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        def _parse_endpoint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        endpoint = _parse_endpoint(d.pop("endpoint"))


        update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_guidance = cls(
            message=message,
            endpoint=endpoint,
        )


        update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_guidance.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_guidance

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
