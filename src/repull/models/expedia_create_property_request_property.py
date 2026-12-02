from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_create_property_request_property_property_type import ExpediaCreatePropertyRequestPropertyPropertyType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_create_property_request_property_address import ExpediaCreatePropertyRequestPropertyAddress
  from ..models.expedia_create_property_request_property_cancellation_policy import ExpediaCreatePropertyRequestPropertyCancellationPolicy
  from ..models.expedia_create_property_request_property_check_in_out import ExpediaCreatePropertyRequestPropertyCheckInOut
  from ..models.expedia_create_property_request_property_legal_entity import ExpediaCreatePropertyRequestPropertyLegalEntity
  from ..models.expedia_create_property_request_property_parking import ExpediaCreatePropertyRequestPropertyParking
  from ..models.expedia_create_property_request_property_payment_methods import ExpediaCreatePropertyRequestPropertyPaymentMethods
  from ..models.expedia_create_property_request_property_photos_item import ExpediaCreatePropertyRequestPropertyPhotosItem
  from ..models.expedia_create_property_request_property_regulatory_item import ExpediaCreatePropertyRequestPropertyRegulatoryItem
  from ..models.expedia_create_property_request_property_tax import ExpediaCreatePropertyRequestPropertyTax
  from ..models.expedia_room_type_input import ExpediaRoomTypeInput





T = TypeVar("T", bound="ExpediaCreatePropertyRequestProperty")



@_attrs_define
class ExpediaCreatePropertyRequestProperty:
    """ 
        Attributes:
            name (str):  Example: Sable Ridge Resort.
            address (ExpediaCreatePropertyRequestPropertyAddress):
            currency (str):  Example: CAD.
            legal_entity (ExpediaCreatePropertyRequestPropertyLegalEntity): Who signs Expedia's contract.
            room_types (list[ExpediaRoomTypeInput]): Units across all room types must total 2 or more.
            tax (ExpediaCreatePropertyRequestPropertyTax):
            property_type (ExpediaCreatePropertyRequestPropertyPropertyType | Unset):  Default:
                ExpediaCreatePropertyRequestPropertyPropertyType.CONDO.
            languages (list[str] | Unset):
            photos (list[ExpediaCreatePropertyRequestPropertyPhotosItem] | Unset):
            close_inventory (bool | Unset): Keep every night closed until sync is turned on, so nothing sells before the
                units are mapped. Default: True.
            publish (bool | Unset): Submit for Expedia's review when done. Default: True.
            check_in_out (ExpediaCreatePropertyRequestPropertyCheckInOut | Unset):
            payment_methods (ExpediaCreatePropertyRequestPropertyPaymentMethods | Unset): Cards the property accepts at the
                property (for stays it collects itself).
            parking (ExpediaCreatePropertyRequestPropertyParking | Unset):
            cancellation_policy (ExpediaCreatePropertyRequestPropertyCancellationPolicy | Unset): `{ freeCancellationHours:
                24 | 48 | 72 }` (after that, the first night is charged) or `{ nonRefundable: true }`.
            regulatory (list[ExpediaCreatePropertyRequestPropertyRegulatoryItem] | Unset): Local registration and licence
                fields, as Partner Central names them for the property's jurisdiction (e.g.
                `registration_number.VACATION_RENTAL.REGISTRATION_NUMBER.ROOM_ID#{roomTypeId}`). `{roomTypeId}` is replaced per
                room type.
     """

    name: str
    address: ExpediaCreatePropertyRequestPropertyAddress
    currency: str
    legal_entity: ExpediaCreatePropertyRequestPropertyLegalEntity
    room_types: list[ExpediaRoomTypeInput]
    tax: ExpediaCreatePropertyRequestPropertyTax
    property_type: ExpediaCreatePropertyRequestPropertyPropertyType | Unset = ExpediaCreatePropertyRequestPropertyPropertyType.CONDO
    languages: list[str] | Unset = UNSET
    photos: list[ExpediaCreatePropertyRequestPropertyPhotosItem] | Unset = UNSET
    close_inventory: bool | Unset = True
    publish: bool | Unset = True
    check_in_out: ExpediaCreatePropertyRequestPropertyCheckInOut | Unset = UNSET
    payment_methods: ExpediaCreatePropertyRequestPropertyPaymentMethods | Unset = UNSET
    parking: ExpediaCreatePropertyRequestPropertyParking | Unset = UNSET
    cancellation_policy: ExpediaCreatePropertyRequestPropertyCancellationPolicy | Unset = UNSET
    regulatory: list[ExpediaCreatePropertyRequestPropertyRegulatoryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_create_property_request_property_address import ExpediaCreatePropertyRequestPropertyAddress
        from ..models.expedia_create_property_request_property_cancellation_policy import ExpediaCreatePropertyRequestPropertyCancellationPolicy
        from ..models.expedia_create_property_request_property_check_in_out import ExpediaCreatePropertyRequestPropertyCheckInOut
        from ..models.expedia_create_property_request_property_legal_entity import ExpediaCreatePropertyRequestPropertyLegalEntity
        from ..models.expedia_create_property_request_property_parking import ExpediaCreatePropertyRequestPropertyParking
        from ..models.expedia_create_property_request_property_payment_methods import ExpediaCreatePropertyRequestPropertyPaymentMethods
        from ..models.expedia_create_property_request_property_photos_item import ExpediaCreatePropertyRequestPropertyPhotosItem
        from ..models.expedia_create_property_request_property_regulatory_item import ExpediaCreatePropertyRequestPropertyRegulatoryItem
        from ..models.expedia_create_property_request_property_tax import ExpediaCreatePropertyRequestPropertyTax
        from ..models.expedia_room_type_input import ExpediaRoomTypeInput
        name = self.name

        address = self.address.to_dict()

        currency = self.currency

        legal_entity = self.legal_entity.to_dict()

        room_types = []
        for room_types_item_data in self.room_types:
            room_types_item = room_types_item_data.to_dict()
            room_types.append(room_types_item)



        tax = self.tax.to_dict()

        property_type: str | Unset = UNSET
        if not isinstance(self.property_type, Unset):
            property_type = self.property_type.value


        languages: list[str] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = self.languages



        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)



        close_inventory = self.close_inventory

        publish = self.publish

        check_in_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in_out, Unset):
            check_in_out = self.check_in_out.to_dict()

        payment_methods: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_methods, Unset):
            payment_methods = self.payment_methods.to_dict()

        parking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parking, Unset):
            parking = self.parking.to_dict()

        cancellation_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cancellation_policy, Unset):
            cancellation_policy = self.cancellation_policy.to_dict()

        regulatory: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.regulatory, Unset):
            regulatory = []
            for regulatory_item_data in self.regulatory:
                regulatory_item = regulatory_item_data.to_dict()
                regulatory.append(regulatory_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "address": address,
            "currency": currency,
            "legalEntity": legal_entity,
            "roomTypes": room_types,
            "tax": tax,
        })
        if property_type is not UNSET:
            field_dict["propertyType"] = property_type
        if languages is not UNSET:
            field_dict["languages"] = languages
        if photos is not UNSET:
            field_dict["photos"] = photos
        if close_inventory is not UNSET:
            field_dict["closeInventory"] = close_inventory
        if publish is not UNSET:
            field_dict["publish"] = publish
        if check_in_out is not UNSET:
            field_dict["checkInOut"] = check_in_out
        if payment_methods is not UNSET:
            field_dict["paymentMethods"] = payment_methods
        if parking is not UNSET:
            field_dict["parking"] = parking
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if regulatory is not UNSET:
            field_dict["regulatory"] = regulatory

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_create_property_request_property_address import ExpediaCreatePropertyRequestPropertyAddress
        from ..models.expedia_create_property_request_property_cancellation_policy import ExpediaCreatePropertyRequestPropertyCancellationPolicy
        from ..models.expedia_create_property_request_property_check_in_out import ExpediaCreatePropertyRequestPropertyCheckInOut
        from ..models.expedia_create_property_request_property_legal_entity import ExpediaCreatePropertyRequestPropertyLegalEntity
        from ..models.expedia_create_property_request_property_parking import ExpediaCreatePropertyRequestPropertyParking
        from ..models.expedia_create_property_request_property_payment_methods import ExpediaCreatePropertyRequestPropertyPaymentMethods
        from ..models.expedia_create_property_request_property_photos_item import ExpediaCreatePropertyRequestPropertyPhotosItem
        from ..models.expedia_create_property_request_property_regulatory_item import ExpediaCreatePropertyRequestPropertyRegulatoryItem
        from ..models.expedia_create_property_request_property_tax import ExpediaCreatePropertyRequestPropertyTax
        from ..models.expedia_room_type_input import ExpediaRoomTypeInput
        d = dict(src_dict)
        name = d.pop("name")

        address = ExpediaCreatePropertyRequestPropertyAddress.from_dict(d.pop("address"))




        currency = d.pop("currency")

        legal_entity = ExpediaCreatePropertyRequestPropertyLegalEntity.from_dict(d.pop("legalEntity"))




        room_types = []
        _room_types = d.pop("roomTypes")
        for room_types_item_data in (_room_types):
            room_types_item = ExpediaRoomTypeInput.from_dict(room_types_item_data)



            room_types.append(room_types_item)


        tax = ExpediaCreatePropertyRequestPropertyTax.from_dict(d.pop("tax"))




        _property_type = d.pop("propertyType", UNSET)
        property_type: ExpediaCreatePropertyRequestPropertyPropertyType | Unset
        if isinstance(_property_type,  Unset):
            property_type = UNSET
        else:
            property_type = ExpediaCreatePropertyRequestPropertyPropertyType(_property_type)




        languages = cast(list[str], d.pop("languages", UNSET))


        _photos = d.pop("photos", UNSET)
        photos: list[ExpediaCreatePropertyRequestPropertyPhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = ExpediaCreatePropertyRequestPropertyPhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        close_inventory = d.pop("closeInventory", UNSET)

        publish = d.pop("publish", UNSET)

        _check_in_out = d.pop("checkInOut", UNSET)
        check_in_out: ExpediaCreatePropertyRequestPropertyCheckInOut | Unset
        if isinstance(_check_in_out,  Unset):
            check_in_out = UNSET
        else:
            check_in_out = ExpediaCreatePropertyRequestPropertyCheckInOut.from_dict(_check_in_out)




        _payment_methods = d.pop("paymentMethods", UNSET)
        payment_methods: ExpediaCreatePropertyRequestPropertyPaymentMethods | Unset
        if isinstance(_payment_methods,  Unset):
            payment_methods = UNSET
        else:
            payment_methods = ExpediaCreatePropertyRequestPropertyPaymentMethods.from_dict(_payment_methods)




        _parking = d.pop("parking", UNSET)
        parking: ExpediaCreatePropertyRequestPropertyParking | Unset
        if isinstance(_parking,  Unset):
            parking = UNSET
        else:
            parking = ExpediaCreatePropertyRequestPropertyParking.from_dict(_parking)




        _cancellation_policy = d.pop("cancellationPolicy", UNSET)
        cancellation_policy: ExpediaCreatePropertyRequestPropertyCancellationPolicy | Unset
        if isinstance(_cancellation_policy,  Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = ExpediaCreatePropertyRequestPropertyCancellationPolicy.from_dict(_cancellation_policy)




        _regulatory = d.pop("regulatory", UNSET)
        regulatory: list[ExpediaCreatePropertyRequestPropertyRegulatoryItem] | Unset = UNSET
        if _regulatory is not UNSET:
            regulatory = []
            for regulatory_item_data in _regulatory:
                regulatory_item = ExpediaCreatePropertyRequestPropertyRegulatoryItem.from_dict(regulatory_item_data)



                regulatory.append(regulatory_item)


        expedia_create_property_request_property = cls(
            name=name,
            address=address,
            currency=currency,
            legal_entity=legal_entity,
            room_types=room_types,
            tax=tax,
            property_type=property_type,
            languages=languages,
            photos=photos,
            close_inventory=close_inventory,
            publish=publish,
            check_in_out=check_in_out,
            payment_methods=payment_methods,
            parking=parking,
            cancellation_policy=cancellation_policy,
            regulatory=regulatory,
        )


        expedia_create_property_request_property.additional_properties = d
        return expedia_create_property_request_property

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
