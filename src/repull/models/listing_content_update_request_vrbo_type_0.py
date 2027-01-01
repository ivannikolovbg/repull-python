from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_update_request_vrbo_type_0_additional_info_type_0 import ListingContentUpdateRequestVrboType0AdditionalInfoType0
  from ..models.listing_content_update_request_vrbo_type_0_amenities_type_0 import ListingContentUpdateRequestVrboType0AmenitiesType0
  from ..models.listing_content_update_request_vrbo_type_0_room_descriptions_type_0 import ListingContentUpdateRequestVrboType0RoomDescriptionsType0
  from ..models.listing_content_update_request_vrbo_type_0_story_type_0 import ListingContentUpdateRequestVrboType0StoryType0





T = TypeVar("T", bound="ListingContentUpdateRequestVrboType0")



@_attrs_define
class ListingContentUpdateRequestVrboType0:
    """ The fields only Vrbo shows, stored with the listing and sent by `POST /v1/listings/{id}/publish/vrbo` (a creation,
    or a push onto a listing already on Vrbo). Partial: a key you send replaces that field, `null` removes it, a key you
    leave out keeps its value; `amenities` and `roomDescriptions` are replaced whole. The whole object is checked before
    anything is written; a refusal names the field (`vrbo.amenities`, …). Field-by-field map:
    https://repull.dev/docs/channels/vrbo/listing-content#vrbo-field-map.

        Attributes:
            property_name (None | str | Unset): Vrbo's internal "Property name" — hosts see it, guests never do. Without it
                Vrbo gets the listing `title`. Example: 101 Lakeview.
            description (None | str | Unset): The Vrbo description, when it differs from the listing's own `description` (at
                least 200 characters; a paragraph naming another platform is left out, as Vrbo refuses it). Without it Vrbo gets
                `description`, then the summary sections. `policies.houseRules` follows it under HOUSE RULES unless it already
                contains them.
            story (ListingContentUpdateRequestVrboType0StoryType0 | None | Unset): Vrbo's "Your story".
            additional_info (ListingContentUpdateRequestVrboType0AdditionalInfoType0 | None | Unset): Vrbo's "Additional
                info" texts.
            minimum_age (int | None | Unset): Minimum age of the main guest. `null` removes it. Example: 18.
            custom_rules (list[str] | None | Unset): Vrbo's own house rules (at most 3, up to 150 characters each, shown in
                Vrbo's house rules). The listing's full `policies.houseRules` text follows the Vrbo description under HOUSE
                RULES (Vrbo has no other free-text place for it), unless the description already contains it.
            amenities (ListingContentUpdateRequestVrboType0AmenitiesType0 | None | Unset): Vrbo amenity fields by group and
                Vrbo field id — the ids Vrbo's own property editor uses, as `GET /v1/channels/vrbo/listings/{id}/amenities`
                lists them (`id`, `type`, `options`, `shownWhen`). A checkbox takes `true`/`false`; a choice one of its
                `options` (`"yes"`, `"no"`, `"free"`, `"8"`, …); a description box text. They win over what the listing's
                `amenities` map to: ticking one option of a Vrbo option group (e.g.
                `outdoorSpace:yes:outdoorAreasGroup:balcony`) un-ticks the options the mapping guessed in that group. Covers
                amenity descriptions (`garage:description`), location and view (`locationAndView`), local attractions, check-out
                instructions (`checkoutInstructions`), Wi-Fi speed, dining seats, emergency exit instructions
                (`homeSafety.instructions`) and the rest. Vrbo checks each id and value when it is written and answers per field
                in the publish job. Example: {'outdoor': {'outdoorSpace': 'yes', 'outdoorSpace:yes:outdoorAreasGroup:balcony':
                True, 'outdoorSpace:yes:outdoorAreasGroup:balcony:description': 'Two private balconies with mountain views.'},
                'climateControl': {'fireplace': True, 'fireplace:description': 'Fireplace in the bright, open living area.'},
                'checkoutInstructions': {'lockTheDoors': True, 'instructionOne': 'Please check your belongings before you
                leave.'}}.
            room_descriptions (ListingContentUpdateRequestVrboType0RoomDescriptionsType0 | None | Unset): Room description
                by room name (`rooms[].roomName`), shown on the Vrbo room of the same name. Vrbo can replace a room description
                but not clear it.
            show_exact_location (bool | None | Unset): Show guests the exact location (else an area).
            parking_directions (None | str | Unset): Parking directions in Vrbo's welcome guide.
     """

    property_name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    story: ListingContentUpdateRequestVrboType0StoryType0 | None | Unset = UNSET
    additional_info: ListingContentUpdateRequestVrboType0AdditionalInfoType0 | None | Unset = UNSET
    minimum_age: int | None | Unset = UNSET
    custom_rules: list[str] | None | Unset = UNSET
    amenities: ListingContentUpdateRequestVrboType0AmenitiesType0 | None | Unset = UNSET
    room_descriptions: ListingContentUpdateRequestVrboType0RoomDescriptionsType0 | None | Unset = UNSET
    show_exact_location: bool | None | Unset = UNSET
    parking_directions: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_update_request_vrbo_type_0_additional_info_type_0 import ListingContentUpdateRequestVrboType0AdditionalInfoType0
        from ..models.listing_content_update_request_vrbo_type_0_amenities_type_0 import ListingContentUpdateRequestVrboType0AmenitiesType0
        from ..models.listing_content_update_request_vrbo_type_0_room_descriptions_type_0 import ListingContentUpdateRequestVrboType0RoomDescriptionsType0
        from ..models.listing_content_update_request_vrbo_type_0_story_type_0 import ListingContentUpdateRequestVrboType0StoryType0
        property_name: None | str | Unset
        if isinstance(self.property_name, Unset):
            property_name = UNSET
        else:
            property_name = self.property_name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        story: dict[str, Any] | None | Unset
        if isinstance(self.story, Unset):
            story = UNSET
        elif isinstance(self.story, ListingContentUpdateRequestVrboType0StoryType0):
            story = self.story.to_dict()
        else:
            story = self.story

        additional_info: dict[str, Any] | None | Unset
        if isinstance(self.additional_info, Unset):
            additional_info = UNSET
        elif isinstance(self.additional_info, ListingContentUpdateRequestVrboType0AdditionalInfoType0):
            additional_info = self.additional_info.to_dict()
        else:
            additional_info = self.additional_info

        minimum_age: int | None | Unset
        if isinstance(self.minimum_age, Unset):
            minimum_age = UNSET
        else:
            minimum_age = self.minimum_age

        custom_rules: list[str] | None | Unset
        if isinstance(self.custom_rules, Unset):
            custom_rules = UNSET
        elif isinstance(self.custom_rules, list):
            custom_rules = self.custom_rules


        else:
            custom_rules = self.custom_rules

        amenities: dict[str, Any] | None | Unset
        if isinstance(self.amenities, Unset):
            amenities = UNSET
        elif isinstance(self.amenities, ListingContentUpdateRequestVrboType0AmenitiesType0):
            amenities = self.amenities.to_dict()
        else:
            amenities = self.amenities

        room_descriptions: dict[str, Any] | None | Unset
        if isinstance(self.room_descriptions, Unset):
            room_descriptions = UNSET
        elif isinstance(self.room_descriptions, ListingContentUpdateRequestVrboType0RoomDescriptionsType0):
            room_descriptions = self.room_descriptions.to_dict()
        else:
            room_descriptions = self.room_descriptions

        show_exact_location: bool | None | Unset
        if isinstance(self.show_exact_location, Unset):
            show_exact_location = UNSET
        else:
            show_exact_location = self.show_exact_location

        parking_directions: None | str | Unset
        if isinstance(self.parking_directions, Unset):
            parking_directions = UNSET
        else:
            parking_directions = self.parking_directions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_name is not UNSET:
            field_dict["propertyName"] = property_name
        if description is not UNSET:
            field_dict["description"] = description
        if story is not UNSET:
            field_dict["story"] = story
        if additional_info is not UNSET:
            field_dict["additionalInfo"] = additional_info
        if minimum_age is not UNSET:
            field_dict["minimumAge"] = minimum_age
        if custom_rules is not UNSET:
            field_dict["customRules"] = custom_rules
        if amenities is not UNSET:
            field_dict["amenities"] = amenities
        if room_descriptions is not UNSET:
            field_dict["roomDescriptions"] = room_descriptions
        if show_exact_location is not UNSET:
            field_dict["showExactLocation"] = show_exact_location
        if parking_directions is not UNSET:
            field_dict["parkingDirections"] = parking_directions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_update_request_vrbo_type_0_additional_info_type_0 import ListingContentUpdateRequestVrboType0AdditionalInfoType0
        from ..models.listing_content_update_request_vrbo_type_0_amenities_type_0 import ListingContentUpdateRequestVrboType0AmenitiesType0
        from ..models.listing_content_update_request_vrbo_type_0_room_descriptions_type_0 import ListingContentUpdateRequestVrboType0RoomDescriptionsType0
        from ..models.listing_content_update_request_vrbo_type_0_story_type_0 import ListingContentUpdateRequestVrboType0StoryType0
        d = dict(src_dict)
        def _parse_property_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        property_name = _parse_property_name(d.pop("propertyName", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_story(data: object) -> ListingContentUpdateRequestVrboType0StoryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                story_type_0 = ListingContentUpdateRequestVrboType0StoryType0.from_dict(data)



                return story_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContentUpdateRequestVrboType0StoryType0 | None | Unset, data)

        story = _parse_story(d.pop("story", UNSET))


        def _parse_additional_info(data: object) -> ListingContentUpdateRequestVrboType0AdditionalInfoType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                additional_info_type_0 = ListingContentUpdateRequestVrboType0AdditionalInfoType0.from_dict(data)



                return additional_info_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContentUpdateRequestVrboType0AdditionalInfoType0 | None | Unset, data)

        additional_info = _parse_additional_info(d.pop("additionalInfo", UNSET))


        def _parse_minimum_age(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        minimum_age = _parse_minimum_age(d.pop("minimumAge", UNSET))


        def _parse_custom_rules(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_rules_type_0 = cast(list[str], data)

                return custom_rules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        custom_rules = _parse_custom_rules(d.pop("customRules", UNSET))


        def _parse_amenities(data: object) -> ListingContentUpdateRequestVrboType0AmenitiesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amenities_type_0 = ListingContentUpdateRequestVrboType0AmenitiesType0.from_dict(data)



                return amenities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContentUpdateRequestVrboType0AmenitiesType0 | None | Unset, data)

        amenities = _parse_amenities(d.pop("amenities", UNSET))


        def _parse_room_descriptions(data: object) -> ListingContentUpdateRequestVrboType0RoomDescriptionsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                room_descriptions_type_0 = ListingContentUpdateRequestVrboType0RoomDescriptionsType0.from_dict(data)



                return room_descriptions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContentUpdateRequestVrboType0RoomDescriptionsType0 | None | Unset, data)

        room_descriptions = _parse_room_descriptions(d.pop("roomDescriptions", UNSET))


        def _parse_show_exact_location(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_exact_location = _parse_show_exact_location(d.pop("showExactLocation", UNSET))


        def _parse_parking_directions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parking_directions = _parse_parking_directions(d.pop("parkingDirections", UNSET))


        listing_content_update_request_vrbo_type_0 = cls(
            property_name=property_name,
            description=description,
            story=story,
            additional_info=additional_info,
            minimum_age=minimum_age,
            custom_rules=custom_rules,
            amenities=amenities,
            room_descriptions=room_descriptions,
            show_exact_location=show_exact_location,
            parking_directions=parking_directions,
        )


        listing_content_update_request_vrbo_type_0.additional_properties = d
        return listing_content_update_request_vrbo_type_0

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
