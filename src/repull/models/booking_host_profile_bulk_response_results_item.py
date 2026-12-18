from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_host_profile_bulk_response_results_item_status import BookingHostProfileBulkResponseResultsItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_host_profile_bulk_response_results_item_errors_item import BookingHostProfileBulkResponseResultsItemErrorsItem
  from ..models.booking_host_profile_bulk_response_results_item_reason import BookingHostProfileBulkResponseResultsItemReason





T = TypeVar("T", bound="BookingHostProfileBulkResponseResultsItem")



@_attrs_define
class BookingHostProfileBulkResponseResultsItem:
    """ 
        Attributes:
            hotel_id (None | str | Unset): Booking.com hotel id; null only for a named listing that maps to no property.
            listing_id (str | Unset): Only for a named listing that could not be resolved.
            status (BookingHostProfileBulkResponseResultsItemStatus | Unset):
            changed (list[str] | Unset): What was written to this property (empty when it already matched).
            errors (list[BookingHostProfileBulkResponseResultsItemErrorsItem] | Unset): When `failed`: each part Booking.com
                (or Repull) refused.
            reason (BookingHostProfileBulkResponseResultsItemReason | Unset): When `skipped` (or a named property that could
                not be used): why.
     """

    hotel_id: None | str | Unset = UNSET
    listing_id: str | Unset = UNSET
    status: BookingHostProfileBulkResponseResultsItemStatus | Unset = UNSET
    changed: list[str] | Unset = UNSET
    errors: list[BookingHostProfileBulkResponseResultsItemErrorsItem] | Unset = UNSET
    reason: BookingHostProfileBulkResponseResultsItemReason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_host_profile_bulk_response_results_item_errors_item import BookingHostProfileBulkResponseResultsItemErrorsItem
        from ..models.booking_host_profile_bulk_response_results_item_reason import BookingHostProfileBulkResponseResultsItemReason
        hotel_id: None | str | Unset
        if isinstance(self.hotel_id, Unset):
            hotel_id = UNSET
        else:
            hotel_id = self.hotel_id

        listing_id = self.listing_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        changed: list[str] | Unset = UNSET
        if not isinstance(self.changed, Unset):
            changed = self.changed



        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)



        reason: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if status is not UNSET:
            field_dict["status"] = status
        if changed is not UNSET:
            field_dict["changed"] = changed
        if errors is not UNSET:
            field_dict["errors"] = errors
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_host_profile_bulk_response_results_item_errors_item import BookingHostProfileBulkResponseResultsItemErrorsItem
        from ..models.booking_host_profile_bulk_response_results_item_reason import BookingHostProfileBulkResponseResultsItemReason
        d = dict(src_dict)
        def _parse_hotel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hotel_id = _parse_hotel_id(d.pop("hotelId", UNSET))


        listing_id = d.pop("listingId", UNSET)

        _status = d.pop("status", UNSET)
        status: BookingHostProfileBulkResponseResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = BookingHostProfileBulkResponseResultsItemStatus(_status)




        changed = cast(list[str], d.pop("changed", UNSET))


        _errors = d.pop("errors", UNSET)
        errors: list[BookingHostProfileBulkResponseResultsItemErrorsItem] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = BookingHostProfileBulkResponseResultsItemErrorsItem.from_dict(errors_item_data)



                errors.append(errors_item)


        _reason = d.pop("reason", UNSET)
        reason: BookingHostProfileBulkResponseResultsItemReason | Unset
        if isinstance(_reason,  Unset):
            reason = UNSET
        else:
            reason = BookingHostProfileBulkResponseResultsItemReason.from_dict(_reason)




        booking_host_profile_bulk_response_results_item = cls(
            hotel_id=hotel_id,
            listing_id=listing_id,
            status=status,
            changed=changed,
            errors=errors,
            reason=reason,
        )


        booking_host_profile_bulk_response_results_item.additional_properties = d
        return booking_host_profile_bulk_response_results_item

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
