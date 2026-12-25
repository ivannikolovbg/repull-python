from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_content_response_source import BookingContentResponseSource
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.booking_content_facility import BookingContentFacility
  from ..models.booking_content_policy import BookingContentPolicy
  from ..models.booking_content_response_contacts_item import BookingContentResponseContactsItem
  from ..models.booking_content_response_description_type_0 import BookingContentResponseDescriptionType0
  from ..models.booking_content_response_photos_item import BookingContentResponsePhotosItem
  from ..models.booking_content_response_settings_type_0 import BookingContentResponseSettingsType0
  from ..models.booking_content_rules import BookingContentRules





T = TypeVar("T", bound="BookingContentResponse")



@_attrs_define
class BookingContentResponse:
    """ `GET /v1/channels/booking/content`. The content sits under a key named for `type`. For a property connected through
    the Booking.com Extranet login, `facilities` and `policies` come from what Repull reads off the Extranet once a day,
    in the same shape, with `source: "extranet"` and `readAt`; other types answer `422 not_available_on_extranet`.

        Attributes:
            type_ (str):
            property_id (str):
            room_id (str | Unset): Echoed when `room_id` was sent.
            source (BookingContentResponseSource | Unset): Present only for Extranet-connected properties.
            read_at (datetime.datetime | None | Unset): When the data was read off the Extranet. Extranet-connected
                properties only.
            facilities (list[BookingContentFacility] | Unset): `type=facilities`.
            policies (list[BookingContentPolicy] | None | Unset): `type=policies`. Null for an Extranet property whose
                cancellation policies have not been read yet (its `rules` may already be there).
            rules (BookingContentRules | None | Unset): `type=policies`, Extranet-connected properties only.
            photos (list[BookingContentResponsePhotosItem] | Unset): `type=photos`: every photo of the property (or of the
                room with `room_id`), across all of Booking.com's pages.
            truncated (bool | Unset): `type=photos`: present only when Repull could not read every page of the photo list;
                `photos` then holds the pages read so far and `truncatedReason` says why.
            truncated_reason (str | Unset): `type=photos`, with `truncated`: why the list stopped early (page limit reached,
                a page Booking.com failed to serve, or a next-page link Repull would not follow).
            description (BookingContentResponseDescriptionType0 | None | Unset): `type=description`.
            settings (BookingContentResponseSettingsType0 | None | Unset): `type=settings`.
            contacts (list[BookingContentResponseContactsItem] | Unset): `type=contacts`.
     """

    type_: str
    property_id: str
    room_id: str | Unset = UNSET
    source: BookingContentResponseSource | Unset = UNSET
    read_at: datetime.datetime | None | Unset = UNSET
    facilities: list[BookingContentFacility] | Unset = UNSET
    policies: list[BookingContentPolicy] | None | Unset = UNSET
    rules: BookingContentRules | None | Unset = UNSET
    photos: list[BookingContentResponsePhotosItem] | Unset = UNSET
    truncated: bool | Unset = UNSET
    truncated_reason: str | Unset = UNSET
    description: BookingContentResponseDescriptionType0 | None | Unset = UNSET
    settings: BookingContentResponseSettingsType0 | None | Unset = UNSET
    contacts: list[BookingContentResponseContactsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_content_facility import BookingContentFacility
        from ..models.booking_content_policy import BookingContentPolicy
        from ..models.booking_content_response_contacts_item import BookingContentResponseContactsItem
        from ..models.booking_content_response_description_type_0 import BookingContentResponseDescriptionType0
        from ..models.booking_content_response_photos_item import BookingContentResponsePhotosItem
        from ..models.booking_content_response_settings_type_0 import BookingContentResponseSettingsType0
        from ..models.booking_content_rules import BookingContentRules
        type_ = self.type_

        property_id = self.property_id

        room_id = self.room_id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value


        read_at: None | str | Unset
        if isinstance(self.read_at, Unset):
            read_at = UNSET
        elif isinstance(self.read_at, datetime.datetime):
            read_at = self.read_at.isoformat()
        else:
            read_at = self.read_at

        facilities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.facilities, Unset):
            facilities = []
            for facilities_item_data in self.facilities:
                facilities_item = facilities_item_data.to_dict()
                facilities.append(facilities_item)



        policies: list[dict[str, Any]] | None | Unset
        if isinstance(self.policies, Unset):
            policies = UNSET
        elif isinstance(self.policies, list):
            policies = []
            for policies_type_0_item_data in self.policies:
                policies_type_0_item = policies_type_0_item_data.to_dict()
                policies.append(policies_type_0_item)


        else:
            policies = self.policies

        rules: dict[str, Any] | None | Unset
        if isinstance(self.rules, Unset):
            rules = UNSET
        elif isinstance(self.rules, BookingContentRules):
            rules = self.rules.to_dict()
        else:
            rules = self.rules

        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)



        truncated = self.truncated

        truncated_reason = self.truncated_reason

        description: dict[str, Any] | None | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, BookingContentResponseDescriptionType0):
            description = self.description.to_dict()
        else:
            description = self.description

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, BookingContentResponseSettingsType0):
            settings = self.settings.to_dict()
        else:
            settings = self.settings

        contacts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.contacts, Unset):
            contacts = []
            for contacts_item_data in self.contacts:
                contacts_item = contacts_item_data.to_dict()
                contacts.append(contacts_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "propertyId": property_id,
        })
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if source is not UNSET:
            field_dict["source"] = source
        if read_at is not UNSET:
            field_dict["readAt"] = read_at
        if facilities is not UNSET:
            field_dict["facilities"] = facilities
        if policies is not UNSET:
            field_dict["policies"] = policies
        if rules is not UNSET:
            field_dict["rules"] = rules
        if photos is not UNSET:
            field_dict["photos"] = photos
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if truncated_reason is not UNSET:
            field_dict["truncatedReason"] = truncated_reason
        if description is not UNSET:
            field_dict["description"] = description
        if settings is not UNSET:
            field_dict["settings"] = settings
        if contacts is not UNSET:
            field_dict["contacts"] = contacts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_content_facility import BookingContentFacility
        from ..models.booking_content_policy import BookingContentPolicy
        from ..models.booking_content_response_contacts_item import BookingContentResponseContactsItem
        from ..models.booking_content_response_description_type_0 import BookingContentResponseDescriptionType0
        from ..models.booking_content_response_photos_item import BookingContentResponsePhotosItem
        from ..models.booking_content_response_settings_type_0 import BookingContentResponseSettingsType0
        from ..models.booking_content_rules import BookingContentRules
        d = dict(src_dict)
        type_ = d.pop("type")

        property_id = d.pop("propertyId")

        room_id = d.pop("roomId", UNSET)

        _source = d.pop("source", UNSET)
        source: BookingContentResponseSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = BookingContentResponseSource(_source)




        def _parse_read_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                read_at_type_0 = isoparse(data)



                return read_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        read_at = _parse_read_at(d.pop("readAt", UNSET))


        _facilities = d.pop("facilities", UNSET)
        facilities: list[BookingContentFacility] | Unset = UNSET
        if _facilities is not UNSET:
            facilities = []
            for facilities_item_data in _facilities:
                facilities_item = BookingContentFacility.from_dict(facilities_item_data)



                facilities.append(facilities_item)


        def _parse_policies(data: object) -> list[BookingContentPolicy] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                policies_type_0 = []
                _policies_type_0 = data
                for policies_type_0_item_data in (_policies_type_0):
                    policies_type_0_item = BookingContentPolicy.from_dict(policies_type_0_item_data)



                    policies_type_0.append(policies_type_0_item)

                return policies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BookingContentPolicy] | None | Unset, data)

        policies = _parse_policies(d.pop("policies", UNSET))


        def _parse_rules(data: object) -> BookingContentRules | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rules_type_1 = BookingContentRules.from_dict(data)



                return rules_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingContentRules | None | Unset, data)

        rules = _parse_rules(d.pop("rules", UNSET))


        _photos = d.pop("photos", UNSET)
        photos: list[BookingContentResponsePhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = BookingContentResponsePhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        truncated = d.pop("truncated", UNSET)

        truncated_reason = d.pop("truncatedReason", UNSET)

        def _parse_description(data: object) -> BookingContentResponseDescriptionType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_0 = BookingContentResponseDescriptionType0.from_dict(data)



                return description_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingContentResponseDescriptionType0 | None | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_settings(data: object) -> BookingContentResponseSettingsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_0 = BookingContentResponseSettingsType0.from_dict(data)



                return settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingContentResponseSettingsType0 | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))


        _contacts = d.pop("contacts", UNSET)
        contacts: list[BookingContentResponseContactsItem] | Unset = UNSET
        if _contacts is not UNSET:
            contacts = []
            for contacts_item_data in _contacts:
                contacts_item = BookingContentResponseContactsItem.from_dict(contacts_item_data)



                contacts.append(contacts_item)


        booking_content_response = cls(
            type_=type_,
            property_id=property_id,
            room_id=room_id,
            source=source,
            read_at=read_at,
            facilities=facilities,
            policies=policies,
            rules=rules,
            photos=photos,
            truncated=truncated,
            truncated_reason=truncated_reason,
            description=description,
            settings=settings,
            contacts=contacts,
        )


        booking_content_response.additional_properties = d
        return booking_content_response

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
