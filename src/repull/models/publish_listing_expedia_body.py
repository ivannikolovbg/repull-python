from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.publish_listing_expedia_body_host_type import PublishListingExpediaBodyHostType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.publish_listing_expedia_body_cancellation_policy import PublishListingExpediaBodyCancellationPolicy
  from ..models.publish_listing_expedia_body_legal_entity import PublishListingExpediaBodyLegalEntity
  from ..models.publish_listing_expedia_body_payment_methods import PublishListingExpediaBodyPaymentMethods
  from ..models.publish_listing_expedia_body_tax import PublishListingExpediaBodyTax





T = TypeVar("T", bound="PublishListingExpediaBody")



@_attrs_define
class PublishListingExpediaBody:
    """ 
        Attributes:
            connection_id (str | Unset): The Expedia connection (`expedia:<id>`, from `GET /v1/connect`). Needed only when
                the workspace has several.
            property_id (str | Unset): Existing Expedia property to fill. Omit to create a property.
            room_type_id (str | Unset): Existing room type to update (with `propertyId`). Omit to create one.
            units (int | Unset): Units the room type sells (the listing is one of them).
            dry_run (bool | Unset): Return the payloads and `missing` only; nothing is sent.
            legal_entity (PublishListingExpediaBodyLegalEntity | Unset): Creating a property: the legal entity Partner
                Central asks for.
            tax (PublishListingExpediaBodyTax | Unset): Creating a property: its tax registration.
            cancellation_policy (PublishListingExpediaBodyCancellationPolicy | Unset):
            payment_methods (PublishListingExpediaBodyPaymentMethods | Unset): Cards the property accepts, e.g. `{ "cards":
                ["Visa"] }`.
            publish (bool | Unset): Creating a property: submit it for Expedia's review when done.
            unit_number (str | Unset): Registration form's apartment or unit number (default: the listing's).
            host_type (PublishListingExpediaBodyHostType | Unset): Registration form's host type (also acknowledges the
                registration statement).
     """

    connection_id: str | Unset = UNSET
    property_id: str | Unset = UNSET
    room_type_id: str | Unset = UNSET
    units: int | Unset = UNSET
    dry_run: bool | Unset = UNSET
    legal_entity: PublishListingExpediaBodyLegalEntity | Unset = UNSET
    tax: PublishListingExpediaBodyTax | Unset = UNSET
    cancellation_policy: PublishListingExpediaBodyCancellationPolicy | Unset = UNSET
    payment_methods: PublishListingExpediaBodyPaymentMethods | Unset = UNSET
    publish: bool | Unset = UNSET
    unit_number: str | Unset = UNSET
    host_type: PublishListingExpediaBodyHostType | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.publish_listing_expedia_body_cancellation_policy import PublishListingExpediaBodyCancellationPolicy
        from ..models.publish_listing_expedia_body_legal_entity import PublishListingExpediaBodyLegalEntity
        from ..models.publish_listing_expedia_body_payment_methods import PublishListingExpediaBodyPaymentMethods
        from ..models.publish_listing_expedia_body_tax import PublishListingExpediaBodyTax
        connection_id = self.connection_id

        property_id = self.property_id

        room_type_id = self.room_type_id

        units = self.units

        dry_run = self.dry_run

        legal_entity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.legal_entity, Unset):
            legal_entity = self.legal_entity.to_dict()

        tax: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax, Unset):
            tax = self.tax.to_dict()

        cancellation_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cancellation_policy, Unset):
            cancellation_policy = self.cancellation_policy.to_dict()

        payment_methods: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_methods, Unset):
            payment_methods = self.payment_methods.to_dict()

        publish = self.publish

        unit_number = self.unit_number

        host_type: str | Unset = UNSET
        if not isinstance(self.host_type, Unset):
            host_type = self.host_type.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if units is not UNSET:
            field_dict["units"] = units
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run
        if legal_entity is not UNSET:
            field_dict["legalEntity"] = legal_entity
        if tax is not UNSET:
            field_dict["tax"] = tax
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if payment_methods is not UNSET:
            field_dict["paymentMethods"] = payment_methods
        if publish is not UNSET:
            field_dict["publish"] = publish
        if unit_number is not UNSET:
            field_dict["unitNumber"] = unit_number
        if host_type is not UNSET:
            field_dict["hostType"] = host_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.publish_listing_expedia_body_cancellation_policy import PublishListingExpediaBodyCancellationPolicy
        from ..models.publish_listing_expedia_body_legal_entity import PublishListingExpediaBodyLegalEntity
        from ..models.publish_listing_expedia_body_payment_methods import PublishListingExpediaBodyPaymentMethods
        from ..models.publish_listing_expedia_body_tax import PublishListingExpediaBodyTax
        d = dict(src_dict)
        connection_id = d.pop("connectionId", UNSET)

        property_id = d.pop("propertyId", UNSET)

        room_type_id = d.pop("roomTypeId", UNSET)

        units = d.pop("units", UNSET)

        dry_run = d.pop("dryRun", UNSET)

        _legal_entity = d.pop("legalEntity", UNSET)
        legal_entity: PublishListingExpediaBodyLegalEntity | Unset
        if isinstance(_legal_entity,  Unset):
            legal_entity = UNSET
        else:
            legal_entity = PublishListingExpediaBodyLegalEntity.from_dict(_legal_entity)




        _tax = d.pop("tax", UNSET)
        tax: PublishListingExpediaBodyTax | Unset
        if isinstance(_tax,  Unset):
            tax = UNSET
        else:
            tax = PublishListingExpediaBodyTax.from_dict(_tax)




        _cancellation_policy = d.pop("cancellationPolicy", UNSET)
        cancellation_policy: PublishListingExpediaBodyCancellationPolicy | Unset
        if isinstance(_cancellation_policy,  Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = PublishListingExpediaBodyCancellationPolicy.from_dict(_cancellation_policy)




        _payment_methods = d.pop("paymentMethods", UNSET)
        payment_methods: PublishListingExpediaBodyPaymentMethods | Unset
        if isinstance(_payment_methods,  Unset):
            payment_methods = UNSET
        else:
            payment_methods = PublishListingExpediaBodyPaymentMethods.from_dict(_payment_methods)




        publish = d.pop("publish", UNSET)

        unit_number = d.pop("unitNumber", UNSET)

        _host_type = d.pop("hostType", UNSET)
        host_type: PublishListingExpediaBodyHostType | Unset
        if isinstance(_host_type,  Unset):
            host_type = UNSET
        else:
            host_type = PublishListingExpediaBodyHostType(_host_type)




        publish_listing_expedia_body = cls(
            connection_id=connection_id,
            property_id=property_id,
            room_type_id=room_type_id,
            units=units,
            dry_run=dry_run,
            legal_entity=legal_entity,
            tax=tax,
            cancellation_policy=cancellation_policy,
            payment_methods=payment_methods,
            publish=publish,
            unit_number=unit_number,
            host_type=host_type,
        )

        return publish_listing_expedia_body

