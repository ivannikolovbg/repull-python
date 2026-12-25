from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_expedia_reservation_access_instructions_response_202_status import GetExpediaReservationAccessInstructionsResponse202Status
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_reservation_access_instructions_response_202_expedia import GetExpediaReservationAccessInstructionsResponse202Expedia
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetExpediaReservationAccessInstructionsResponse202")



@_attrs_define
class GetExpediaReservationAccessInstructionsResponse202:
    """ 
        Attributes:
            status (GetExpediaReservationAccessInstructionsResponse202Status | Unset):
            job_id (str | Unset):
            poll (str | Unset):
            expedia (GetExpediaReservationAccessInstructionsResponse202Expedia | Unset): The Expedia property and room type
                the listing is a unit of.
            message (str | Unset):
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    status: GetExpediaReservationAccessInstructionsResponse202Status | Unset = UNSET
    job_id: str | Unset = UNSET
    poll: str | Unset = UNSET
    expedia: GetExpediaReservationAccessInstructionsResponse202Expedia | Unset = UNSET
    message: str | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_reservation_access_instructions_response_202_expedia import GetExpediaReservationAccessInstructionsResponse202Expedia
        from ..models.import_notice import ImportNotice
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        job_id = self.job_id

        poll = self.poll

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()

        message = self.message

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if poll is not UNSET:
            field_dict["poll"] = poll
        if expedia is not UNSET:
            field_dict["expedia"] = expedia
        if message is not UNSET:
            field_dict["message"] = message
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_reservation_access_instructions_response_202_expedia import GetExpediaReservationAccessInstructionsResponse202Expedia
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: GetExpediaReservationAccessInstructionsResponse202Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = GetExpediaReservationAccessInstructionsResponse202Status(_status)




        job_id = d.pop("jobId", UNSET)

        poll = d.pop("poll", UNSET)

        _expedia = d.pop("expedia", UNSET)
        expedia: GetExpediaReservationAccessInstructionsResponse202Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = GetExpediaReservationAccessInstructionsResponse202Expedia.from_dict(_expedia)




        message = d.pop("message", UNSET)

        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_expedia_reservation_access_instructions_response_202 = cls(
            status=status,
            job_id=job_id,
            poll=poll,
            expedia=expedia,
            message=message,
            import_notice=import_notice,
        )


        get_expedia_reservation_access_instructions_response_202.additional_properties = d
        return get_expedia_reservation_access_instructions_response_202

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
