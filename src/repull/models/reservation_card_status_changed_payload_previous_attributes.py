from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReservationCardStatusChangedPayloadPreviousAttributes")



@_attrs_define
class ReservationCardStatusChangedPayloadPreviousAttributes:
    """ The card status before: `{ "cardStatus": … }` (`null` the first time).

        Example:
            {'cardStatus': 'verified'}

        Attributes:
            card_status (None | str | Unset):  Example: verified.
     """

    card_status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        card_status: None | str | Unset
        if isinstance(self.card_status, Unset):
            card_status = UNSET
        else:
            card_status = self.card_status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if card_status is not UNSET:
            field_dict["cardStatus"] = card_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_card_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        card_status = _parse_card_status(d.pop("cardStatus", UNSET))


        reservation_card_status_changed_payload_previous_attributes = cls(
            card_status=card_status,
        )


        reservation_card_status_changed_payload_previous_attributes.additional_properties = d
        return reservation_card_status_changed_payload_previous_attributes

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
