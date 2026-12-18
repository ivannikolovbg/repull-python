from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_host_messages_about_host import BookingHostMessagesAboutHost
  from ..models.booking_host_messages_family_tips import BookingHostMessagesFamilyTips
  from ..models.booking_host_messages_neighbourhood import BookingHostMessagesNeighbourhood
  from ..models.booking_host_messages_welcome import BookingHostMessagesWelcome





T = TypeVar("T", bound="BookingHostMessages")



@_attrs_define
class BookingHostMessages:
    """ Host messages by type, then by Booking.com language code. `aboutHost` = Booking.com `owner_info` ("about the host" /
    "about the company"), `neighbourhood` = `neighborhood_info`, `welcome` = `welcome_message`, `familyTips` =
    Booking.com family tips. One message per type and language, at most 2,000 characters. Languages: ar, bg, ca, cs, da,
    de, el, en-gb, en-us, es, es-ar, es-mx, et, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, ko, lt, lv, ms, nl, no, pl,
    pt-br, pt-pt, ro, ru, sk, sl, sr, sv, th, tl, tr, uk, vi, zh-cn, zh-tw.

        Attributes:
            about_host (BookingHostMessagesAboutHost | Unset):  Example: {'en-gb': 'We are a family-run company renting
                apartments across Stockholm since 2015.', 'sv': 'Vi är ett familjeföretag som hyr ut lägenheter i Stockholm
                sedan 2015.'}.
            neighbourhood (BookingHostMessagesNeighbourhood | Unset):  Example: {'en-gb': 'Quiet street, five minutes from
                the metro.'}.
            welcome (BookingHostMessagesWelcome | Unset):
            family_tips (BookingHostMessagesFamilyTips | Unset):
     """

    about_host: BookingHostMessagesAboutHost | Unset = UNSET
    neighbourhood: BookingHostMessagesNeighbourhood | Unset = UNSET
    welcome: BookingHostMessagesWelcome | Unset = UNSET
    family_tips: BookingHostMessagesFamilyTips | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_host_messages_about_host import BookingHostMessagesAboutHost
        from ..models.booking_host_messages_family_tips import BookingHostMessagesFamilyTips
        from ..models.booking_host_messages_neighbourhood import BookingHostMessagesNeighbourhood
        from ..models.booking_host_messages_welcome import BookingHostMessagesWelcome
        about_host: dict[str, Any] | Unset = UNSET
        if not isinstance(self.about_host, Unset):
            about_host = self.about_host.to_dict()

        neighbourhood: dict[str, Any] | Unset = UNSET
        if not isinstance(self.neighbourhood, Unset):
            neighbourhood = self.neighbourhood.to_dict()

        welcome: dict[str, Any] | Unset = UNSET
        if not isinstance(self.welcome, Unset):
            welcome = self.welcome.to_dict()

        family_tips: dict[str, Any] | Unset = UNSET
        if not isinstance(self.family_tips, Unset):
            family_tips = self.family_tips.to_dict()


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
        from ..models.booking_host_messages_about_host import BookingHostMessagesAboutHost
        from ..models.booking_host_messages_family_tips import BookingHostMessagesFamilyTips
        from ..models.booking_host_messages_neighbourhood import BookingHostMessagesNeighbourhood
        from ..models.booking_host_messages_welcome import BookingHostMessagesWelcome
        d = dict(src_dict)
        _about_host = d.pop("aboutHost", UNSET)
        about_host: BookingHostMessagesAboutHost | Unset
        if isinstance(_about_host,  Unset):
            about_host = UNSET
        else:
            about_host = BookingHostMessagesAboutHost.from_dict(_about_host)




        _neighbourhood = d.pop("neighbourhood", UNSET)
        neighbourhood: BookingHostMessagesNeighbourhood | Unset
        if isinstance(_neighbourhood,  Unset):
            neighbourhood = UNSET
        else:
            neighbourhood = BookingHostMessagesNeighbourhood.from_dict(_neighbourhood)




        _welcome = d.pop("welcome", UNSET)
        welcome: BookingHostMessagesWelcome | Unset
        if isinstance(_welcome,  Unset):
            welcome = UNSET
        else:
            welcome = BookingHostMessagesWelcome.from_dict(_welcome)




        _family_tips = d.pop("familyTips", UNSET)
        family_tips: BookingHostMessagesFamilyTips | Unset
        if isinstance(_family_tips,  Unset):
            family_tips = UNSET
        else:
            family_tips = BookingHostMessagesFamilyTips.from_dict(_family_tips)




        booking_host_messages = cls(
            about_host=about_host,
            neighbourhood=neighbourhood,
            welcome=welcome,
            family_tips=family_tips,
        )


        booking_host_messages.additional_properties = d
        return booking_host_messages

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
