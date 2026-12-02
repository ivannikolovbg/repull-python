from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_property_update_cancellation_policy import ExpediaPropertyUpdateCancellationPolicy
  from ..models.expedia_property_update_check_in_out import ExpediaPropertyUpdateCheckInOut
  from ..models.expedia_property_update_parking import ExpediaPropertyUpdateParking
  from ..models.expedia_property_update_payment_methods import ExpediaPropertyUpdatePaymentMethods
  from ..models.expedia_property_update_regulatory_item import ExpediaPropertyUpdateRegulatoryItem





T = TypeVar("T", bound="ExpediaPropertyUpdate")



@_attrs_define
class ExpediaPropertyUpdate:
    """ 
        Attributes:
            check_in_out (ExpediaPropertyUpdateCheckInOut | Unset):
            payment_methods (ExpediaPropertyUpdatePaymentMethods | Unset): Cards the property accepts at the property (for
                stays it collects itself).
            parking (ExpediaPropertyUpdateParking | Unset):
            cancellation_policy (ExpediaPropertyUpdateCancellationPolicy | Unset): `{ freeCancellationHours: 24 | 48 | 72 }`
                (after that, the first night is charged) or `{ nonRefundable: true }`.
            regulatory (list[ExpediaPropertyUpdateRegulatoryItem] | Unset): Local registration and licence fields, as
                Partner Central names them for the property's jurisdiction (e.g.
                `registration_number.VACATION_RENTAL.REGISTRATION_NUMBER.ROOM_ID#{roomTypeId}`). `{roomTypeId}` is replaced per
                room type.
     """

    check_in_out: ExpediaPropertyUpdateCheckInOut | Unset = UNSET
    payment_methods: ExpediaPropertyUpdatePaymentMethods | Unset = UNSET
    parking: ExpediaPropertyUpdateParking | Unset = UNSET
    cancellation_policy: ExpediaPropertyUpdateCancellationPolicy | Unset = UNSET
    regulatory: list[ExpediaPropertyUpdateRegulatoryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_property_update_cancellation_policy import ExpediaPropertyUpdateCancellationPolicy
        from ..models.expedia_property_update_check_in_out import ExpediaPropertyUpdateCheckInOut
        from ..models.expedia_property_update_parking import ExpediaPropertyUpdateParking
        from ..models.expedia_property_update_payment_methods import ExpediaPropertyUpdatePaymentMethods
        from ..models.expedia_property_update_regulatory_item import ExpediaPropertyUpdateRegulatoryItem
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
        })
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
        from ..models.expedia_property_update_cancellation_policy import ExpediaPropertyUpdateCancellationPolicy
        from ..models.expedia_property_update_check_in_out import ExpediaPropertyUpdateCheckInOut
        from ..models.expedia_property_update_parking import ExpediaPropertyUpdateParking
        from ..models.expedia_property_update_payment_methods import ExpediaPropertyUpdatePaymentMethods
        from ..models.expedia_property_update_regulatory_item import ExpediaPropertyUpdateRegulatoryItem
        d = dict(src_dict)
        _check_in_out = d.pop("checkInOut", UNSET)
        check_in_out: ExpediaPropertyUpdateCheckInOut | Unset
        if isinstance(_check_in_out,  Unset):
            check_in_out = UNSET
        else:
            check_in_out = ExpediaPropertyUpdateCheckInOut.from_dict(_check_in_out)




        _payment_methods = d.pop("paymentMethods", UNSET)
        payment_methods: ExpediaPropertyUpdatePaymentMethods | Unset
        if isinstance(_payment_methods,  Unset):
            payment_methods = UNSET
        else:
            payment_methods = ExpediaPropertyUpdatePaymentMethods.from_dict(_payment_methods)




        _parking = d.pop("parking", UNSET)
        parking: ExpediaPropertyUpdateParking | Unset
        if isinstance(_parking,  Unset):
            parking = UNSET
        else:
            parking = ExpediaPropertyUpdateParking.from_dict(_parking)




        _cancellation_policy = d.pop("cancellationPolicy", UNSET)
        cancellation_policy: ExpediaPropertyUpdateCancellationPolicy | Unset
        if isinstance(_cancellation_policy,  Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = ExpediaPropertyUpdateCancellationPolicy.from_dict(_cancellation_policy)




        _regulatory = d.pop("regulatory", UNSET)
        regulatory: list[ExpediaPropertyUpdateRegulatoryItem] | Unset = UNSET
        if _regulatory is not UNSET:
            regulatory = []
            for regulatory_item_data in _regulatory:
                regulatory_item = ExpediaPropertyUpdateRegulatoryItem.from_dict(regulatory_item_data)



                regulatory.append(regulatory_item)


        expedia_property_update = cls(
            check_in_out=check_in_out,
            payment_methods=payment_methods,
            parking=parking,
            cancellation_policy=cancellation_policy,
            regulatory=regulatory,
        )


        expedia_property_update.additional_properties = d
        return expedia_property_update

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
