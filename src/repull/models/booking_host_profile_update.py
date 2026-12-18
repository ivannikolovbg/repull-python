from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_host_profile_update_host_location import BookingHostProfileUpdateHostLocation
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.booking_host_profile_update_messages import BookingHostProfileUpdateMessages





T = TypeVar("T", bound="BookingHostProfileUpdate")



@_attrs_define
class BookingHostProfileUpdate:
    """ Body of `PUT /v1/channels/booking/properties/{id}/host-profile`. Every field is optional; fields (and message
    languages) you leave out stay as they are.

        Attributes:
            name_or_company (str | Unset): The host's name, or the company name. `""` clears it. Example: Acme Stays.
            is_company_profile (bool | Unset): `true`: a company profile (name + logo); `false`: a person.
            host_location (BookingHostProfileUpdateHostLocation | Unset):
            built_date (datetime.date | Unset): YYYY-MM-DD. Booking.com cannot clear a date once set.
            renovated_date (datetime.date | Unset): YYYY-MM-DD.
            renting_since (datetime.date | Unset): YYYY-MM-DD.
            languages_spoken (list[str] | Unset): Booking.com language codes; replaces the list, `[]` clears it. Example:
                ['en-gb', 'sv'].
            photo_url (None | str | Unset): http(s) URL of the host photo or logo (JPEG or PNG, up to 15 MB), downloaded by
                Repull and uploaded to Booking.com. `null` removes the photo.
            messages (BookingHostProfileUpdateMessages | Unset): Host messages by type, then language: `{ "aboutHost": {
                "en-gb": "…", "sv": "…" } }`. A language set to `null` or `""` removes that message; a type set to `null`
                removes it in every language.
     """

    name_or_company: str | Unset = UNSET
    is_company_profile: bool | Unset = UNSET
    host_location: BookingHostProfileUpdateHostLocation | Unset = UNSET
    built_date: datetime.date | Unset = UNSET
    renovated_date: datetime.date | Unset = UNSET
    renting_since: datetime.date | Unset = UNSET
    languages_spoken: list[str] | Unset = UNSET
    photo_url: None | str | Unset = UNSET
    messages: BookingHostProfileUpdateMessages | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_host_profile_update_messages import BookingHostProfileUpdateMessages
        name_or_company = self.name_or_company

        is_company_profile = self.is_company_profile

        host_location: str | Unset = UNSET
        if not isinstance(self.host_location, Unset):
            host_location = self.host_location.value


        built_date: str | Unset = UNSET
        if not isinstance(self.built_date, Unset):
            built_date = self.built_date.isoformat()

        renovated_date: str | Unset = UNSET
        if not isinstance(self.renovated_date, Unset):
            renovated_date = self.renovated_date.isoformat()

        renting_since: str | Unset = UNSET
        if not isinstance(self.renting_since, Unset):
            renting_since = self.renting_since.isoformat()

        languages_spoken: list[str] | Unset = UNSET
        if not isinstance(self.languages_spoken, Unset):
            languages_spoken = self.languages_spoken



        photo_url: None | str | Unset
        if isinstance(self.photo_url, Unset):
            photo_url = UNSET
        else:
            photo_url = self.photo_url

        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name_or_company is not UNSET:
            field_dict["nameOrCompany"] = name_or_company
        if is_company_profile is not UNSET:
            field_dict["isCompanyProfile"] = is_company_profile
        if host_location is not UNSET:
            field_dict["hostLocation"] = host_location
        if built_date is not UNSET:
            field_dict["builtDate"] = built_date
        if renovated_date is not UNSET:
            field_dict["renovatedDate"] = renovated_date
        if renting_since is not UNSET:
            field_dict["rentingSince"] = renting_since
        if languages_spoken is not UNSET:
            field_dict["languagesSpoken"] = languages_spoken
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url
        if messages is not UNSET:
            field_dict["messages"] = messages

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_host_profile_update_messages import BookingHostProfileUpdateMessages
        d = dict(src_dict)
        name_or_company = d.pop("nameOrCompany", UNSET)

        is_company_profile = d.pop("isCompanyProfile", UNSET)

        _host_location = d.pop("hostLocation", UNSET)
        host_location: BookingHostProfileUpdateHostLocation | Unset
        if isinstance(_host_location,  Unset):
            host_location = UNSET
        else:
            host_location = BookingHostProfileUpdateHostLocation(_host_location)




        _built_date = d.pop("builtDate", UNSET)
        built_date: datetime.date | Unset
        if isinstance(_built_date,  Unset):
            built_date = UNSET
        else:
            built_date = isoparse(_built_date).date()




        _renovated_date = d.pop("renovatedDate", UNSET)
        renovated_date: datetime.date | Unset
        if isinstance(_renovated_date,  Unset):
            renovated_date = UNSET
        else:
            renovated_date = isoparse(_renovated_date).date()




        _renting_since = d.pop("rentingSince", UNSET)
        renting_since: datetime.date | Unset
        if isinstance(_renting_since,  Unset):
            renting_since = UNSET
        else:
            renting_since = isoparse(_renting_since).date()




        languages_spoken = cast(list[str], d.pop("languagesSpoken", UNSET))


        def _parse_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_url = _parse_photo_url(d.pop("photoUrl", UNSET))


        _messages = d.pop("messages", UNSET)
        messages: BookingHostProfileUpdateMessages | Unset
        if isinstance(_messages,  Unset):
            messages = UNSET
        else:
            messages = BookingHostProfileUpdateMessages.from_dict(_messages)




        booking_host_profile_update = cls(
            name_or_company=name_or_company,
            is_company_profile=is_company_profile,
            host_location=host_location,
            built_date=built_date,
            renovated_date=renovated_date,
            renting_since=renting_since,
            languages_spoken=languages_spoken,
            photo_url=photo_url,
            messages=messages,
        )


        booking_host_profile_update.additional_properties = d
        return booking_host_profile_update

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
