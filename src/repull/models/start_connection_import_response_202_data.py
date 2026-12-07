from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.start_connection_import_response_202_data_scope import StartConnectionImportResponse202DataScope
from ..models.start_connection_import_response_202_data_status import StartConnectionImportResponse202DataStatus
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="StartConnectionImportResponse202Data")



@_attrs_define
class StartConnectionImportResponse202Data:
    """ 
        Attributes:
            connection (str): The connection handle, e.g. `airbnb:1234567` or `hostaway:27434`.
            scope (StartConnectionImportResponse202DataScope):
            status (StartConnectionImportResponse202DataStatus): `queued`: the import was started or resumed (`202`).
                Booking.com Extranet, Vrbo and Expedia only (`200`): `running` when an import is already running and
                progressing, `up_to_date` when the latest import finished in full.
            queued_at (datetime.datetime | None): When the import was queued (`running`: when the running import started).
                `null` for `up_to_date`.
            import_id (None | str): The import's id on `GET /v1/connections/{id}/imports` and in the `account.import.*`
                webhooks.
            replaced_import_id (None | str): Airbnb and PMS `full`: an earlier import of this account that no worker had
                picked up, closed as `failed` (`did_not_start`) and replaced by this one (PMS `listings` too). Booking.com
                Extranet and Vrbo: the earlier import that stopped (partial, failed or stalled) and that this one takes over
                from.
     """

    connection: str
    scope: StartConnectionImportResponse202DataScope
    status: StartConnectionImportResponse202DataStatus
    queued_at: datetime.datetime | None
    import_id: None | str
    replaced_import_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        connection = self.connection

        scope = self.scope.value

        status = self.status.value

        queued_at: None | str
        if isinstance(self.queued_at, datetime.datetime):
            queued_at = self.queued_at.isoformat()
        else:
            queued_at = self.queued_at

        import_id: None | str
        import_id = self.import_id

        replaced_import_id: None | str
        replaced_import_id = self.replaced_import_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "connection": connection,
            "scope": scope,
            "status": status,
            "queuedAt": queued_at,
            "importId": import_id,
            "replacedImportId": replaced_import_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection = d.pop("connection")

        scope = StartConnectionImportResponse202DataScope(d.pop("scope"))




        status = StartConnectionImportResponse202DataStatus(d.pop("status"))




        def _parse_queued_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queued_at_type_0 = isoparse(data)



                return queued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        queued_at = _parse_queued_at(d.pop("queuedAt"))


        def _parse_import_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        import_id = _parse_import_id(d.pop("importId"))


        def _parse_replaced_import_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        replaced_import_id = _parse_replaced_import_id(d.pop("replacedImportId"))


        start_connection_import_response_202_data = cls(
            connection=connection,
            scope=scope,
            status=status,
            queued_at=queued_at,
            import_id=import_id,
            replaced_import_id=replaced_import_id,
        )


        start_connection_import_response_202_data.additional_properties = d
        return start_connection_import_response_202_data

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
