from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.guest_reputation import GuestReputation





T = TypeVar("T", bound="ListInquiriesResponse200DataItemGuest")



@_attrs_define
class ListInquiriesResponse200DataItemGuest:
    """ Who asked. Airbnb shares only the guest’s first name before they book; the last name and phone number arrive on the
    reservation (`GET /v1/reservations/{id}`) once they do.

        Attributes:
            id (None | str | Unset): Repull guest id. Example: 365763.
            first_name (None | str | Unset):  Example: Ximena.
            reputation (GuestReputation | None | Unset): Airbnb inquiries only: the guest's Airbnb reputation (reviews from
                hosts, verified, joined). Airbnb gives it on a guest's reservations, not on inquiries, so it is known only for a
                guest who has booked or requested one of your listings before; otherwise `null`. Absent on other channels.
     """

    id: None | str | Unset = UNSET
    first_name: None | str | Unset = UNSET
    reputation: GuestReputation | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.guest_reputation import GuestReputation
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        reputation: dict[str, Any] | None | Unset
        if isinstance(self.reputation, Unset):
            reputation = UNSET
        elif isinstance(self.reputation, GuestReputation):
            reputation = self.reputation.to_dict()
        else:
            reputation = self.reputation


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if reputation is not UNSET:
            field_dict["reputation"] = reputation

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.guest_reputation import GuestReputation
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))


        def _parse_reputation(data: object) -> GuestReputation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reputation_type_1 = GuestReputation.from_dict(data)



                return reputation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestReputation | None | Unset, data)

        reputation = _parse_reputation(d.pop("reputation", UNSET))


        list_inquiries_response_200_data_item_guest = cls(
            id=id,
            first_name=first_name,
            reputation=reputation,
        )


        list_inquiries_response_200_data_item_guest.additional_properties = d
        return list_inquiries_response_200_data_item_guest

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
