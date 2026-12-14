from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_payment_collection_collected_by import ReservationPaymentCollectionCollectedBy
from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_virtual_card import ReservationVirtualCard





T = TypeVar("T", bound="ReservationPaymentCollection")



@_attrs_define
class ReservationPaymentCollection:
    """ Who collects the guest's payment for this booking.

        Attributes:
            collected_by (ReservationPaymentCollectionCollectedBy): `channel`: the channel takes the guest's money and pays
                the property (by bank transfer or a virtual card). `property`: the guest pays the property directly. Example:
                channel.
            virtual_card (None | ReservationVirtualCard): The virtual card the channel pays the property with. `null` when
                payment is not by virtual card.
     """

    collected_by: ReservationPaymentCollectionCollectedBy
    virtual_card: None | ReservationVirtualCard
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_virtual_card import ReservationVirtualCard
        collected_by = self.collected_by.value

        virtual_card: dict[str, Any] | None
        if isinstance(self.virtual_card, ReservationVirtualCard):
            virtual_card = self.virtual_card.to_dict()
        else:
            virtual_card = self.virtual_card


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "collectedBy": collected_by,
            "virtualCard": virtual_card,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_virtual_card import ReservationVirtualCard
        d = dict(src_dict)
        collected_by = ReservationPaymentCollectionCollectedBy(d.pop("collectedBy"))




        def _parse_virtual_card(data: object) -> None | ReservationVirtualCard:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                virtual_card_type_1 = ReservationVirtualCard.from_dict(data)



                return virtual_card_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationVirtualCard, data)

        virtual_card = _parse_virtual_card(d.pop("virtualCard"))


        reservation_payment_collection = cls(
            collected_by=collected_by,
            virtual_card=virtual_card,
        )


        reservation_payment_collection.additional_properties = d
        return reservation_payment_collection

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
