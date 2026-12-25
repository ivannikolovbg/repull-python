from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_host_profile_host_location import BookingHostProfileHostLocation
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.booking_host_messages import BookingHostMessages
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetBookingHostProfileResponse200")



@_attrs_define
class GetBookingHostProfileResponse200:
    """ 
        Attributes:
            listing_id (str | Unset): Repull listing id echoed back. Example: 30084.
            hotel_id (str | Unset): Booking.com hotel id of the property. Example: 17319836.
            other_hotel_ids (list[str] | Unset): Other Booking.com properties this listing is published under (pass one as
                `?hotel_id=`).
            profile_exists (bool | Unset): `false` when the property has no host profile on Booking.com yet; the fields
                below are then empty.
            name_or_company (None | str | Unset): The host's name, or the company name. Example: Acme Stays.
            is_company_profile (bool | None | Unset): `true`: a company (name + logo); `false`: a person.
            host_location (BookingHostProfileHostLocation | Unset): Whether the host lives at or next to the property.
            built_date (datetime.date | None | Unset):  Example: 2015-06-01.
            renovated_date (datetime.date | None | Unset): Booking.com `renovating_date`.
            renting_since (datetime.date | None | Unset): Since when the property has been rented out (Booking.com
                `renting_date`).
            photo_url (None | str | Unset): Booking.com's copy of the host photo or logo.
            languages_spoken (list[str] | Unset): Booking.com language codes. Example: ['en-gb', 'sv'].
            messages (BookingHostMessages | Unset): Host messages by type, then by Booking.com language code. `aboutHost` =
                Booking.com `owner_info` ("about the host" / "about the company"), `neighbourhood` = `neighborhood_info`,
                `welcome` = `welcome_message`, `familyTips` = Booking.com family tips. One message per type and language, at
                most 2,000 characters. Languages: ar, bg, ca, cs, da, de, el, en-gb, en-us, es, es-ar, es-mx, et, fi, fr, he,
                hi, hr, hu, id, is, it, ja, ka, ko, lt, lv, ms, nl, no, pl, pt-br, pt-pt, ro, ru, sk, sl, sr, sv, th, tl, tr,
                uk, vi, zh-cn, zh-tw.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    listing_id: str | Unset = UNSET
    hotel_id: str | Unset = UNSET
    other_hotel_ids: list[str] | Unset = UNSET
    profile_exists: bool | Unset = UNSET
    name_or_company: None | str | Unset = UNSET
    is_company_profile: bool | None | Unset = UNSET
    host_location: BookingHostProfileHostLocation | Unset = UNSET
    built_date: datetime.date | None | Unset = UNSET
    renovated_date: datetime.date | None | Unset = UNSET
    renting_since: datetime.date | None | Unset = UNSET
    photo_url: None | str | Unset = UNSET
    languages_spoken: list[str] | Unset = UNSET
    messages: BookingHostMessages | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_host_messages import BookingHostMessages
        from ..models.import_notice import ImportNotice
        listing_id = self.listing_id

        hotel_id = self.hotel_id

        other_hotel_ids: list[str] | Unset = UNSET
        if not isinstance(self.other_hotel_ids, Unset):
            other_hotel_ids = self.other_hotel_ids



        profile_exists = self.profile_exists

        name_or_company: None | str | Unset
        if isinstance(self.name_or_company, Unset):
            name_or_company = UNSET
        else:
            name_or_company = self.name_or_company

        is_company_profile: bool | None | Unset
        if isinstance(self.is_company_profile, Unset):
            is_company_profile = UNSET
        else:
            is_company_profile = self.is_company_profile

        host_location: str | Unset = UNSET
        if not isinstance(self.host_location, Unset):
            host_location = self.host_location.value


        built_date: None | str | Unset
        if isinstance(self.built_date, Unset):
            built_date = UNSET
        elif isinstance(self.built_date, datetime.date):
            built_date = self.built_date.isoformat()
        else:
            built_date = self.built_date

        renovated_date: None | str | Unset
        if isinstance(self.renovated_date, Unset):
            renovated_date = UNSET
        elif isinstance(self.renovated_date, datetime.date):
            renovated_date = self.renovated_date.isoformat()
        else:
            renovated_date = self.renovated_date

        renting_since: None | str | Unset
        if isinstance(self.renting_since, Unset):
            renting_since = UNSET
        elif isinstance(self.renting_since, datetime.date):
            renting_since = self.renting_since.isoformat()
        else:
            renting_since = self.renting_since

        photo_url: None | str | Unset
        if isinstance(self.photo_url, Unset):
            photo_url = UNSET
        else:
            photo_url = self.photo_url

        languages_spoken: list[str] | Unset = UNSET
        if not isinstance(self.languages_spoken, Unset):
            languages_spoken = self.languages_spoken



        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if other_hotel_ids is not UNSET:
            field_dict["otherHotelIds"] = other_hotel_ids
        if profile_exists is not UNSET:
            field_dict["profileExists"] = profile_exists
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
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url
        if languages_spoken is not UNSET:
            field_dict["languagesSpoken"] = languages_spoken
        if messages is not UNSET:
            field_dict["messages"] = messages
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_host_messages import BookingHostMessages
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        hotel_id = d.pop("hotelId", UNSET)

        other_hotel_ids = cast(list[str], d.pop("otherHotelIds", UNSET))


        profile_exists = d.pop("profileExists", UNSET)

        def _parse_name_or_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_or_company = _parse_name_or_company(d.pop("nameOrCompany", UNSET))


        def _parse_is_company_profile(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_company_profile = _parse_is_company_profile(d.pop("isCompanyProfile", UNSET))


        _host_location = d.pop("hostLocation", UNSET)
        host_location: BookingHostProfileHostLocation | Unset
        if isinstance(_host_location,  Unset):
            host_location = UNSET
        else:
            host_location = BookingHostProfileHostLocation(_host_location)




        def _parse_built_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                built_date_type_0 = isoparse(data).date()



                return built_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        built_date = _parse_built_date(d.pop("builtDate", UNSET))


        def _parse_renovated_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                renovated_date_type_0 = isoparse(data).date()



                return renovated_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        renovated_date = _parse_renovated_date(d.pop("renovatedDate", UNSET))


        def _parse_renting_since(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                renting_since_type_0 = isoparse(data).date()



                return renting_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        renting_since = _parse_renting_since(d.pop("rentingSince", UNSET))


        def _parse_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_url = _parse_photo_url(d.pop("photoUrl", UNSET))


        languages_spoken = cast(list[str], d.pop("languagesSpoken", UNSET))


        _messages = d.pop("messages", UNSET)
        messages: BookingHostMessages | Unset
        if isinstance(_messages,  Unset):
            messages = UNSET
        else:
            messages = BookingHostMessages.from_dict(_messages)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_booking_host_profile_response_200 = cls(
            listing_id=listing_id,
            hotel_id=hotel_id,
            other_hotel_ids=other_hotel_ids,
            profile_exists=profile_exists,
            name_or_company=name_or_company,
            is_company_profile=is_company_profile,
            host_location=host_location,
            built_date=built_date,
            renovated_date=renovated_date,
            renting_since=renting_since,
            photo_url=photo_url,
            languages_spoken=languages_spoken,
            messages=messages,
            import_notice=import_notice,
        )


        get_booking_host_profile_response_200.additional_properties = d
        return get_booking_host_profile_response_200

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
