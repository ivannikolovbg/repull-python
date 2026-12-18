from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_host_profile_update_messages_about_host_type_0 import BookingHostProfileUpdateMessagesAboutHostType0
  from ..models.booking_host_profile_update_messages_family_tips_type_0 import BookingHostProfileUpdateMessagesFamilyTipsType0
  from ..models.booking_host_profile_update_messages_neighbourhood_type_0 import BookingHostProfileUpdateMessagesNeighbourhoodType0
  from ..models.booking_host_profile_update_messages_welcome_type_0 import BookingHostProfileUpdateMessagesWelcomeType0





T = TypeVar("T", bound="BookingHostProfileUpdateMessages")



@_attrs_define
class BookingHostProfileUpdateMessages:
    """ Host messages by type, then language: `{ "aboutHost": { "en-gb": "…", "sv": "…" } }`. A language set to `null` or
    `""` removes that message; a type set to `null` removes it in every language.

        Attributes:
            about_host (BookingHostProfileUpdateMessagesAboutHostType0 | None | Unset):
            neighbourhood (BookingHostProfileUpdateMessagesNeighbourhoodType0 | None | Unset):
            welcome (BookingHostProfileUpdateMessagesWelcomeType0 | None | Unset):
            family_tips (BookingHostProfileUpdateMessagesFamilyTipsType0 | None | Unset):
     """

    about_host: BookingHostProfileUpdateMessagesAboutHostType0 | None | Unset = UNSET
    neighbourhood: BookingHostProfileUpdateMessagesNeighbourhoodType0 | None | Unset = UNSET
    welcome: BookingHostProfileUpdateMessagesWelcomeType0 | None | Unset = UNSET
    family_tips: BookingHostProfileUpdateMessagesFamilyTipsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_host_profile_update_messages_about_host_type_0 import BookingHostProfileUpdateMessagesAboutHostType0
        from ..models.booking_host_profile_update_messages_family_tips_type_0 import BookingHostProfileUpdateMessagesFamilyTipsType0
        from ..models.booking_host_profile_update_messages_neighbourhood_type_0 import BookingHostProfileUpdateMessagesNeighbourhoodType0
        from ..models.booking_host_profile_update_messages_welcome_type_0 import BookingHostProfileUpdateMessagesWelcomeType0
        about_host: dict[str, Any] | None | Unset
        if isinstance(self.about_host, Unset):
            about_host = UNSET
        elif isinstance(self.about_host, BookingHostProfileUpdateMessagesAboutHostType0):
            about_host = self.about_host.to_dict()
        else:
            about_host = self.about_host

        neighbourhood: dict[str, Any] | None | Unset
        if isinstance(self.neighbourhood, Unset):
            neighbourhood = UNSET
        elif isinstance(self.neighbourhood, BookingHostProfileUpdateMessagesNeighbourhoodType0):
            neighbourhood = self.neighbourhood.to_dict()
        else:
            neighbourhood = self.neighbourhood

        welcome: dict[str, Any] | None | Unset
        if isinstance(self.welcome, Unset):
            welcome = UNSET
        elif isinstance(self.welcome, BookingHostProfileUpdateMessagesWelcomeType0):
            welcome = self.welcome.to_dict()
        else:
            welcome = self.welcome

        family_tips: dict[str, Any] | None | Unset
        if isinstance(self.family_tips, Unset):
            family_tips = UNSET
        elif isinstance(self.family_tips, BookingHostProfileUpdateMessagesFamilyTipsType0):
            family_tips = self.family_tips.to_dict()
        else:
            family_tips = self.family_tips


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if about_host is not UNSET:
            field_dict["aboutHost"] = about_host
        if neighbourhood is not UNSET:
            field_dict["neighbourhood"] = neighbourhood
        if welcome is not UNSET:
            field_dict["welcome"] = welcome
        if family_tips is not UNSET:
            field_dict["familyTips"] = family_tips

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_host_profile_update_messages_about_host_type_0 import BookingHostProfileUpdateMessagesAboutHostType0
        from ..models.booking_host_profile_update_messages_family_tips_type_0 import BookingHostProfileUpdateMessagesFamilyTipsType0
        from ..models.booking_host_profile_update_messages_neighbourhood_type_0 import BookingHostProfileUpdateMessagesNeighbourhoodType0
        from ..models.booking_host_profile_update_messages_welcome_type_0 import BookingHostProfileUpdateMessagesWelcomeType0
        d = dict(src_dict)
        def _parse_about_host(data: object) -> BookingHostProfileUpdateMessagesAboutHostType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                about_host_type_0 = BookingHostProfileUpdateMessagesAboutHostType0.from_dict(data)



                return about_host_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingHostProfileUpdateMessagesAboutHostType0 | None | Unset, data)

        about_host = _parse_about_host(d.pop("aboutHost", UNSET))


        def _parse_neighbourhood(data: object) -> BookingHostProfileUpdateMessagesNeighbourhoodType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                neighbourhood_type_0 = BookingHostProfileUpdateMessagesNeighbourhoodType0.from_dict(data)



                return neighbourhood_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingHostProfileUpdateMessagesNeighbourhoodType0 | None | Unset, data)

        neighbourhood = _parse_neighbourhood(d.pop("neighbourhood", UNSET))


        def _parse_welcome(data: object) -> BookingHostProfileUpdateMessagesWelcomeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                welcome_type_0 = BookingHostProfileUpdateMessagesWelcomeType0.from_dict(data)



                return welcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingHostProfileUpdateMessagesWelcomeType0 | None | Unset, data)

        welcome = _parse_welcome(d.pop("welcome", UNSET))


        def _parse_family_tips(data: object) -> BookingHostProfileUpdateMessagesFamilyTipsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                family_tips_type_0 = BookingHostProfileUpdateMessagesFamilyTipsType0.from_dict(data)



                return family_tips_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingHostProfileUpdateMessagesFamilyTipsType0 | None | Unset, data)

        family_tips = _parse_family_tips(d.pop("familyTips", UNSET))


        booking_host_profile_update_messages = cls(
            about_host=about_host,
            neighbourhood=neighbourhood,
            welcome=welcome,
            family_tips=family_tips,
        )


        booking_host_profile_update_messages.additional_properties = d
        return booking_host_profile_update_messages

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
