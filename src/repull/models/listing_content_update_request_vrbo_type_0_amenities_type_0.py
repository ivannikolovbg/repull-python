from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_update_request_vrbo_type_0_amenities_type_0_additional_property import ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty





T = TypeVar("T", bound="ListingContentUpdateRequestVrboType0AmenitiesType0")



@_attrs_define
class ListingContentUpdateRequestVrboType0AmenitiesType0:
    """ Vrbo amenity fields by group and Vrbo field id — the ids Vrbo's own property editor uses, as `GET
    /v1/channels/vrbo/listings/{id}/amenities` lists them (`id`, `type`, `options`, `shownWhen`). A checkbox takes
    `true`/`false`; a choice one of its `options` (`"yes"`, `"no"`, `"free"`, `"8"`, …); a description box text. They
    win over what the listing's `amenities` map to: ticking one option of a Vrbo option group (e.g.
    `outdoorSpace:yes:outdoorAreasGroup:balcony`) un-ticks the options the mapping guessed in that group. Covers amenity
    descriptions (`garage:description`), location and view (`locationAndView`), local attractions, check-out
    instructions (`checkoutInstructions`), Wi-Fi speed, dining seats, emergency exit instructions
    (`homeSafety.instructions`) and the rest. Vrbo checks each id and value when it is written and answers per field in
    the publish job.

        Example:
            {'outdoor': {'outdoorSpace': 'yes', 'outdoorSpace:yes:outdoorAreasGroup:balcony': True,
                'outdoorSpace:yes:outdoorAreasGroup:balcony:description': 'Two private balconies with mountain views.'},
                'climateControl': {'fireplace': True, 'fireplace:description': 'Fireplace in the bright, open living area.'},
                'checkoutInstructions': {'lockTheDoors': True, 'instructionOne': 'Please check your belongings before you
                leave.'}}

     """

    additional_properties: dict[str, ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_update_request_vrbo_type_0_amenities_type_0_additional_property import ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty
        
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()


        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_update_request_vrbo_type_0_amenities_type_0_additional_property import ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty
        d = dict(src_dict)
        listing_content_update_request_vrbo_type_0_amenities_type_0 = cls(
        )


        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty.from_dict(prop_dict)



            additional_properties[prop_name] = additional_property

        listing_content_update_request_vrbo_type_0_amenities_type_0.additional_properties = additional_properties
        return listing_content_update_request_vrbo_type_0_amenities_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ListingContentUpdateRequestVrboType0AmenitiesType0AdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
